"""Independent TCP client for the in-game WoT BigWorld REPL.

Runs in the Python 3.11 host application. The game-side server is external;
this module only implements the client side of its UTF-8 framed protocol.
"""
import socket
import threading


class REPLProtocolError(RuntimeError):
    """The peer sent a malformed or unexpected protocol frame."""


class REPLCommandError(RuntimeError):
    """The REPL executed a command and returned an ERROR frame."""


class TCPREPLTransport:
    """Synchronous, serialized TCP client for the WoT REPL.

    A single connection carries one command at a time. Commands are never
    retried automatically: replaying Python code after a broken connection
    could execute a state-changing command twice.
    """

    HEADER_LIMIT = 128
    COMMAND_LIMIT = 16 * 1024 * 1024
    FRAME_LIMIT = 1024 * 1024

    def __init__(self, host="127.0.0.1", port=2222, timeout=5.0,
                 max_response_bytes=64 * 1024 * 1024,
                 command_timeout=300.0):
        self.host = str(host)
        self.port = int(port)
        self.timeout = self._positive_timeout(timeout, "connect timeout")
        self.command_timeout = self._positive_timeout(
            command_timeout, "command timeout", allow_none=True)
        self.max_response_bytes = int(max_response_bytes)
        if self.max_response_bytes < 1:
            raise ValueError("max_response_bytes must be positive")

        self.sock = None
        self.hello = None
        self._io_lock = threading.RLock()
        self._state_lock = threading.Lock()
        self._command_id = 0

    @staticmethod
    def _positive_timeout(value, label, allow_none=False):
        if value is None and allow_none:
            return None
        value = float(value)
        if value <= 0:
            raise ValueError("%s must be positive" % label)
        return value

    @property
    def connected(self):
        with self._state_lock:
            return self.sock is not None

    def connect(self):
        """Connect and validate the initial HELLO frame."""
        with self._io_lock:
            with self._state_lock:
                if self.sock is not None:
                    return self.hello

            sock = socket.create_connection(
                (self.host, self.port), timeout=self.timeout)
            try:
                sock.settimeout(self.timeout)
                frame_type, command_id, payload = self._read_frame(
                    sock, self.FRAME_LIMIT)
                if frame_type != "HELLO" or command_id != 0:
                    raise REPLProtocolError(
                        "Expected HELLO 0, received %s %d" %
                        (frame_type, command_id))

                sock.settimeout(self.command_timeout)
                with self._state_lock:
                    self.sock = sock
                    self.hello = payload
                return payload
            except Exception:
                try:
                    sock.close()
                except OSError:
                    pass
                raise

    def disconnect(self):
        """Close the connection and clear all connection-specific state."""
        with self._io_lock:
            with self._state_lock:
                sock = self.sock
                self.sock = None
                self.hello = None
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

    def set_command_timeout(self, timeout):
        """Change the socket timeout used while waiting for command frames."""
        timeout = self._positive_timeout(
            timeout, "command timeout", allow_none=True)
        with self._io_lock:
            self.command_timeout = timeout
            with self._state_lock:
                sock = self.sock
            if sock is not None:
                sock.settimeout(timeout)

    @staticmethod
    def _recv_exact(sock, size):
        if size < 0:
            raise REPLProtocolError("Negative frame payload size")
        chunks = []
        remaining = size
        while remaining:
            chunk = sock.recv(remaining)
            if not chunk:
                raise ConnectionError(
                    "REPL connection closed during frame payload")
            chunks.append(chunk)
            remaining -= len(chunk)
        return b"".join(chunks)

    @classmethod
    def _read_frame(cls, sock, max_payload_bytes=None):
        """Read and validate one frame; payload length is measured in bytes."""
        if max_payload_bytes is None:
            max_payload_bytes = cls.FRAME_LIMIT

        header = bytearray()
        while True:
            char = cls._recv_exact(sock, 1)
            if char == b"\\n":
                break
            header.extend(char)
            if len(header) > cls.HEADER_LIMIT:
                raise REPLProtocolError("REPL frame header is too long")

        try:
            parts = bytes(header).decode("ascii").split()
            if len(parts) != 3:
                raise ValueError("expected three header fields")
            frame_type = parts[0]
            command_id = int(parts[1])
            payload_size = int(parts[2])
            if frame_type not in ("HELLO", "RESULT", "ERROR", "END"):
                raise ValueError("unknown frame type %r" % frame_type)
            if command_id < 0:
                raise ValueError("negative command ID")
            if payload_size < 0 or payload_size > max_payload_bytes:
                raise ValueError("payload size exceeds configured limit")
            if frame_type == "END" and payload_size != 0:
                raise ValueError("END frame must have an empty payload")
        except (UnicodeDecodeError, ValueError) as exc:
            raise REPLProtocolError("Invalid REPL frame header: %s" % exc)

        raw_payload = cls._recv_exact(sock, payload_size) if payload_size else b""
        try:
            payload = raw_payload.decode("utf-8")
        except UnicodeDecodeError as exc:
            raise REPLProtocolError("REPL sent invalid UTF-8: %s" % exc)
        return frame_type, command_id, payload

    def execute(self, source):
        """Send one command and return all RESULT text up to its END frame."""
        if not isinstance(source, str):
            raise TypeError("REPL source must be text")
        payload = source.encode("utf-8")
        if len(payload) > self.COMMAND_LIMIT:
            raise ValueError(
                "Command size limit exceeded (%d > %d bytes)" %
                (len(payload), self.COMMAND_LIMIT))

        with self._io_lock:
            with self._state_lock:
                sock = self.sock
            if sock is None:
                raise ConnectionError("REPL is not connected")

            self._command_id += 1
            command_id = self._command_id
            header = ("COMMAND %d %d\\n" %
                      (command_id, len(payload))).encode("ascii")

            try:
                sock.sendall(header + payload)
                output = []
                errors = []
                total_bytes = 0

                while True:
                    remaining = self.max_response_bytes - total_bytes
                    frame_type, response_id, text = self._read_frame(
                        sock, min(self.FRAME_LIMIT, remaining))
                    if response_id != command_id:
                        raise REPLProtocolError(
                            "Unexpected response ID %d (expected %d)" %
                            (response_id, command_id))

                    if frame_type == "END":
                        break
                    if frame_type == "HELLO":
                        raise REPLProtocolError(
                            "Unexpected HELLO frame during command response")

                    frame_bytes = len(text.encode("utf-8"))
                    total_bytes += frame_bytes
                    if total_bytes > self.max_response_bytes:
                        raise REPLProtocolError(
                            "REPL response exceeded configured safety limit")

                    if frame_type == "RESULT":
                        output.append(text)
                    elif frame_type == "ERROR":
                        errors.append(text)

                if errors:
                    raise REPLCommandError("".join(errors))
                return "".join(output)

            except REPLCommandError:
                # A normal command exception does not invalidate the socket;
                # the server has sent END and is ready for the next command.
                raise
            except Exception:
                # A protocol/transport failure leaves stream framing uncertain.
                # Drop the socket and require an explicit reconnect.
                self.disconnect()
                raise
