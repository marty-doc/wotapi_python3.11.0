"""Serialized client for the legacy WoT framed TCP REPL protocol."""
from __future__ import annotations

import socket
import threading
import time


class REPLError(RuntimeError):
    pass


class REPLClient:
    """One persistent connection; requests are serialized and never pipelined."""

    def __init__(self, host="127.0.0.1", port=2222, timeout=120,
                 connect_timeout=5, max_command_bytes=1048576,
                 max_response_bytes=16777216):
        self.host, self.port = str(host), int(port)
        self.timeout = float(timeout)
        self.connect_timeout = float(connect_timeout)
        self.max_command_bytes = int(max_command_bytes)
        self.max_response_bytes = int(max_response_bytes)
        if not (0 < self.port < 65536):
            raise ValueError("REPL port must be between 1 and 65535")
        if min(self.timeout, self.connect_timeout) <= 0:
            raise ValueError("REPL timeouts must be positive")
        if min(self.max_command_bytes, self.max_response_bytes) <= 0:
            raise ValueError("REPL size limits must be positive")
        self._lock = threading.RLock()
        self._socket = None
        self._reader = None
        self._sequence = 0
        self._observer = None

    def set_observer(self, callback):
        """Set best-effort telemetry callback; it never affects REPL behavior."""
        self._observer = callback

    def _emit(self, event, **details):
        callback = self._observer
        if callback is not None:
            try:
                callback(event, details)
            except Exception:
                pass

    def close(self):
        with self._lock:
            reader, sock = self._reader, self._socket
            self._reader = self._socket = None
            if reader:
                try:
                    reader.close()
                except OSError:
                    pass
            if sock:
                try:
                    sock.shutdown(socket.SHUT_RDWR)
                except OSError:
                    pass
                try:
                    sock.close()
                except OSError:
                    pass

    def _read_exact(self, size):
        if size < 0 or size > self.max_response_bytes:
            raise REPLError("REPL frame exceeds configured response limit")
        chunks = []
        remaining = size
        while remaining:
            chunk = self._reader.read(remaining)
            if not chunk:
                raise REPLError("REPL disconnected during frame payload")
            chunks.append(chunk)
            remaining -= len(chunk)
        return b"".join(chunks)

    def _read_frame(self):
        line = self._reader.readline(129)
        if not line or len(line) > 128 or not line.endswith(b"\n"):
            raise REPLError("Invalid or missing REPL frame header")
        try:
            parts = line[:-1].decode("ascii", "strict").split()
            if len(parts) != 3:
                raise ValueError("expected three fields")
            kind = parts[0]
            command_id = int(parts[1])
            size = int(parts[2])
        except (UnicodeError, ValueError) as exc:
            raise REPLError("Malformed REPL frame header: " + str(exc)) from exc
        if kind not in ("HELLO", "RESULT", "ERROR", "END"):
            raise REPLError("Unknown REPL frame: " + kind)
        if command_id < 0:
            raise REPLError("Negative REPL command identifier")
        return kind, command_id, self._read_exact(size)

    def connect(self):
        if self._socket is not None and self._reader is not None:
            return
        self.close()
        sock = socket.create_connection(
            (self.host, self.port), timeout=self.connect_timeout
        )
        try:
            sock.settimeout(self.timeout)
            reader = sock.makefile("rb")
            self._socket, self._reader = sock, reader
            kind, command_id, _body = self._read_frame()
            if (kind, command_id) != ("HELLO", 0):
                raise REPLError("Expected initial HELLO frame")
            # Command identifiers are scoped to one TCP session. After a
            # disconnect, the bridge starts a fresh session and expects 1 again.
            self._sequence = 0
        except Exception:
            if self._socket is None:
                try:
                    sock.close()
                except OSError:
                    pass
            else:
                self.close()
            raise

    def request(self, source):
        if not isinstance(source, str):
            raise TypeError("REPL source must be text")
        payload = source.encode("utf-8")
        if not payload or len(payload) > self.max_command_bytes:
            raise ValueError("REPL command is empty or exceeds the size limit")

        started = time.perf_counter()
        self._emit("START", command_bytes=len(payload))
        with self._lock:
            try:
                self.connect()
                self._sequence += 1
                sequence = self._sequence
                header = ("COMMAND %d %d\n" % (sequence, len(payload))).encode("ascii")
                self._socket.sendall(header + payload)

                chunks = []
                errors = []
                total = 0
                while True:
                    kind, command_id, body = self._read_frame()
                    if command_id != sequence:
                        raise REPLError("REPL response sequence mismatch")
                    if kind in ("RESULT", "ERROR"):
                        total += len(body)
                        if total > self.max_response_bytes:
                            raise REPLError("REPL response exceeds configured size limit")
                        if kind == "ERROR":
                            errors.append(body)
                        else:
                            chunks.append(body)
                    elif kind == "END":
                        if body:
                            raise REPLError("END frame must be empty")
                        if errors:
                            detail = b"".join(errors).decode("utf-8", "replace")
                            raise REPLError("REPL command failed: " + detail[:4000])
                        result = b"".join(chunks).decode("utf-8", "replace")
                        self._emit("END", duration_sec="%.3f" % (time.perf_counter()-started), response_bytes=total, sequence=sequence)
                        return result
                    else:
                        raise REPLError("Unexpected HELLO frame")
            except Exception as exc:
                self._emit("ERROR", duration_sec="%.3f" % (time.perf_counter()-started), error=type(exc).__name__, detail=str(exc)[:240])
                self.close()
                raise

    def test_connection(self):
        result = self.request("print('WOT_REPL_CONNECTION_OK')")
        if "WOT_REPL_CONNECTION_OK" not in result:
            raise REPLError("REPL answered but harmless test marker was not returned")
        return result
