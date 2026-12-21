"""TCP transport for the in-game WoT BigWorld REPL.

This module runs on the Python 3.11 application side.
"""
import socket
import threading


class REPLProtocolError(RuntimeError):
    pass


class REPLCommandError(RuntimeError):
    pass


class TCPREPLTransport:
    """Synchronous, serialized client for the game's UTF-8 framed TCP REPL."""

    def __init__(self, host="127.0.0.1", port=2222, timeout=5.0,
                 max_response_bytes=64 * 1024 * 1024):
        self.host = str(host)
        self.port = int(port)
        self.timeout = float(timeout)
        self.command_timeout = 60.0
        self.max_response_bytes = int(max_response_bytes)
        self.sock = None
        self._io_lock = threading.RLock()
        self._state_lock = threading.Lock()
        self._command_id = 0
        self.hello = None

    @property
    def connected(self):
        with self._state_lock:
            return self.sock is not None

    def connect(self):
        with self._io_lock:
            if self.connected:
                return self.hello
            sock = socket.create_connection(
                (self.host, self.port), timeout=self.timeout)
            sock.settimeout(self.timeout)
            try:
                frame_type, command_id, payload = self._read_frame(sock)
                if frame_type != "HELLO" or command_id != 0:
                    raise REPLProtocolError(
                        "Server did not send the expected HELLO frame")
                self.hello = payload
                sock.settimeout(self.command_timeout)
                with self._state_lock:
                    self.sock = sock
                return payload
            except Exception:
                try:
                    sock.close()
                except OSError:
                    pass
                raise

    def disconnect(self):
        with self._state_lock:
            sock = self.sock
            self.sock = None
        if sock is not None:
            try:
                sock.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            try:
                sock.close()
            except OSError:
                pass

    close = disconnect

    @staticmethod
    def _recv_exact(sock, size):
        chunks = []
        remaining = size
        while remaining:
            chunk = sock.recv(remaining)
            if not chunk:
                raise ConnectionError("REPL connection closed by server")
            chunks.append(chunk)
            remaining -= len(chunk)
        return b"".join(chunks)

    @classmethod
    def _read_frame(cls, sock, max_payload_bytes=1024 * 1024):
        """Read one frame, enforcing a caller-specific payload limit."""
        header = bytearray()
        while True:
            char = cls._recv_exact(sock, 1)
            if char == b"\n":
                break
            header.extend(char)
            if len(header) > 128:
                raise REPLProtocolError("REPL frame header is too long")
        try:
            parts = bytes(header).decode("ascii").split()
            if len(parts) != 3:
                raise ValueError("expected three header fields")
            frame_type = parts[0]
            command_id = int(parts[1])
            payload_size = int(parts[2])
            if payload_size < 0 or payload_size > max_payload_bytes:
                raise ValueError("payload size is outside the frame limit")
        except (UnicodeDecodeError, ValueError) as exc:
            raise REPLProtocolError("Invalid REPL frame header: %s" % exc)
        payload = cls._recv_exact(sock, payload_size) if payload_size else b""
        try:
            decoded = payload.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise REPLProtocolError("REPL sent invalid UTF-8: %s" % exc)
        return frame_type, command_id, decoded

    def execute(self, source):
        if not isinstance(source, str):
            raise TypeError("REPL source must be text")
        payload = source.encode("utf-8")
        with self._io_lock:
            with self._state_lock:
                sock = self.sock
            if sock is None:
                raise ConnectionError("REPL is not connected")
            self._command_id += 1
            command_id = self._command_id
            header = ("COMMAND %d %d\n" %
                      (command_id, len(payload))).encode("ascii")
            try:
                sock.sendall(header + payload)
                output = []
                errors = []
                total = 0
                while True:
                    remaining_limit = self.max_response_bytes - total
                    frame_type, response_id, text = self._read_frame(
                        sock, max_payload_bytes=remaining_limit)
                    if response_id != command_id:
                        raise REPLProtocolError(
                            "Unexpected response ID %d (expected %d)" %
                            (response_id, command_id))
                    if frame_type == "END":
                        break
                    if frame_type == "RESULT":
                        output.append(text)
                        total += len(text.encode("utf-8"))
                    elif frame_type == "ERROR":
                        errors.append(text)
                        total += len(text.encode("utf-8"))
                    else:
                        raise REPLProtocolError(
                            "Unexpected REPL frame type: %s" % frame_type)
                    if total > self.max_response_bytes:
                        raise REPLProtocolError(
                            "REPL response exceeded configured safety limit")
                if errors:
                    raise REPLCommandError("".join(errors))
                return "".join(output)
            except REPLCommandError:
                raise
            except Exception:
                self.disconnect()
                raise
