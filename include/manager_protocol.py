"""Common process-message protocol and non-blocking worker client.

The GUI can poll this client from its Tk event loop; no worker operation should
run on the GUI thread. Payloads are JSON-compatible dictionaries.
"""
import json
import multiprocessing
import queue
import threading
import time
import traceback
import uuid


PROTOCOL_VERSION = 1
STATES = ("STOPPED", "STARTING", "RUNNING", "BUSY", "ERROR", "STOPPING")


def make_message(kind, request_id=None, payload=None, component=None):
    return {
        "protocol": PROTOCOL_VERSION,
        "id": request_id or uuid.uuid4().hex,
        "kind": str(kind),
        "component": component,
        "time": time.time(),
        "payload": payload if payload is not None else {},
    }


def validate_message(message):
    if not isinstance(message, dict):
        raise TypeError("IPC message must be a dictionary")
    if message.get("protocol") != PROTOCOL_VERSION:
        raise ValueError("Unsupported IPC protocol version")
    if not message.get("kind") or not isinstance(message.get("payload"), dict):
        raise ValueError("Malformed IPC message")
    return message


def encode_message(message):
    return json.dumps(validate_message(message), ensure_ascii=True,
                      separators=(",", ":"))


def decode_message(value):
    if isinstance(value, bytes):
        value = value.decode("utf-8")
    return validate_message(json.loads(value))


class ProcessWorker:
    """Spawn a dedicated process and communicate without blocking the caller."""

    def __init__(self, target, args=(), name="wot-worker", logger=None,
                 start_method=None):
        self.target = target
        self.args = tuple(args)
        self.name = name
        self.logger = logger
        self.context = (
            multiprocessing.get_context(start_method)
            if start_method else multiprocessing.get_context())
        self.inbox = self.context.Queue()
        self.outbox = self.context.Queue()
        self.process = None
        self.state = "STOPPED"
        self.started_at = None
        self.last_heartbeat = None
        self._pending = {}
        self._deferred = []
        self._lock = threading.RLock()

    def start(self):
        with self._lock:
            if self.process is not None and self.process.is_alive():
                return self.status()
            self.state = "STARTING"
            self.process = self.context.Process(
                target=self.target,
                args=(self.inbox, self.outbox) + self.args,
                name=self.name,
                daemon=True,
            )
            self.process.start()
            self.started_at = time.time()
            self.state = "RUNNING"
            return self.status()

    def send(self, kind, payload=None, request_id=None):
        with self._lock:
            if self.process is None or not self.process.is_alive():
                raise RuntimeError("%s process is not running" % self.name)
            message = make_message(kind, request_id, payload, self.name)
            self.inbox.put(message)
            self._pending[message["id"]] = time.time()
            return message["id"]

    def call(self, kind, payload=None, timeout=120.0):
        """Send one RPC and wait for its matching reply; ignore heartbeats."""
        request_id = self.send(kind, payload)
        deadline = time.time() + max(0.1, float(timeout))
        while True:
            remaining = deadline - time.time()
            if remaining <= 0:
                self._pending.pop(request_id, None)
                raise TimeoutError("%s request timed out: %s" % (self.name, kind))
            try:
                message = self.outbox.get(timeout=min(0.25, remaining))
            except queue.Empty:
                if self.process is None or not self.process.is_alive():
                    raise RuntimeError("%s process stopped during %s" % (self.name, kind))
                continue
            try:
                message = validate_message(message)
            except Exception:
                if self.logger:
                    self.logger.exception("Invalid IPC message from %s", self.name)
                continue
            if message.get("kind") == "HEARTBEAT":
                self.last_heartbeat = message.get("time", time.time())
                continue
            if message.get("id") != request_id:
                self._deferred.append(message)
                continue
            self._pending.pop(request_id, None)
            if message.get("kind") == "ERROR":
                payload = message.get("payload", {})
                raise RuntimeError("%s: %s\\n%s" % (
                    self.name, payload.get("error", "worker error"),
                    payload.get("traceback", "")))
            if message.get("kind") != "RESULT":
                raise RuntimeError("Unexpected %s response: %s" % (
                    self.name, message.get("kind")))
            return message.get("payload", {}).get("result")

    def poll(self, limit=100):
        messages = []
        while self._deferred and len(messages) < max(1, int(limit)):
            messages.append(self._deferred.pop(0))
        for unused in range(max(1, int(limit)) - len(messages)):
            try:
                message = self.outbox.get_nowait()
            except queue.Empty:
                break
            try:
                message = validate_message(message)
            except Exception:
                if self.logger:
                    self.logger.exception("Invalid IPC message from %s", self.name)
                continue
            if message.get("kind") == "HEARTBEAT":
                self.last_heartbeat = message.get("time", time.time())
            request_id = message.get("id")
            if request_id in self._pending and message.get("kind") in (
                    "RESULT", "ERROR", "CANCELLED"):
                self._pending.pop(request_id, None)
            messages.append(message)
        if self.process is not None and not self.process.is_alive():
            self.state = "ERROR" if self.process.exitcode else "STOPPED"
        return messages

    def status(self):
        alive = bool(self.process is not None and self.process.is_alive())
        return {
            "name": self.name,
            "state": (
                self.state if alive else
                ("ERROR" if self.process is not None and self.process.exitcode
                 else "STOPPED")),
            "pid": self.process.pid if self.process is not None else None,
            "exitcode": self.process.exitcode if self.process is not None else None,
            "heartbeat": self.last_heartbeat,
            "pending": len(self._pending),
        }

    def stop(self, timeout=5.0):
        with self._lock:
            if self.process is None:
                self.state = "STOPPED"
                return self.status()
            if self.process.is_alive():
                self.state = "STOPPING"
                try:
                    self.send("SHUTDOWN", {})
                except Exception:
                    pass
                self.process.join(max(0.1, float(timeout)))
                if self.process.is_alive():
                    self.process.terminate()
                    self.process.join(1.0)
            self.state = "STOPPED"
            return self.status()

    def close(self):
        self.stop()
        for channel in (self.inbox, self.outbox):
            try:
                channel.close()
                channel.join_thread()
            except Exception:
                pass


def worker_loop(inbox, outbox, handler, component="worker",
                heartbeat_seconds=2.0):
    """Reusable worker loop; handler(kind, payload) returns a JSON-safe value."""
    last_heartbeat = 0.0
    running = True
    while running:
        now = time.time()
        if now - last_heartbeat >= heartbeat_seconds:
            outbox.put(make_message("HEARTBEAT", payload={"state": "RUNNING"},
                                    component=component))
            last_heartbeat = now
        try:
            message = inbox.get(timeout=0.25)
        except queue.Empty:
            continue
        request_id = None
        try:
            message = validate_message(message)
            request_id = message["id"]
            if message["kind"] == "SHUTDOWN":
                outbox.put(make_message("RESULT", request_id,
                                        {"stopped": True}, component))
                running = False
                continue
            result = handler(message["kind"], message["payload"])
            outbox.put(make_message("RESULT", request_id,
                                    {"result": result}, component))
        except BaseException as exc:
            outbox.put(make_message(
                "ERROR", request_id,
                {"error": repr(exc), "traceback": traceback.format_exc()},
                component,
            ))


class ProcessDataManagerProxy:
    """Synchronous service facade; all storage ownership stays in its worker."""
    def __init__(self, worker, root):
        from pathlib import Path
        self.worker = worker
        self.root = Path(root)

    def __getattr__(self, name):
        if name.startswith("_"):
            raise AttributeError(name)

        def invoke(*args, **kwargs):
            return self.worker.call("CALL", {
                "operation": name, "args": list(args), "kwargs": kwargs
            })
        return invoke
