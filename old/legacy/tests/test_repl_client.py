import io
import unittest
from unittest import mock

from ai_assistant.repl_client import REPLClient, REPLError


class FakeSocket:
    def __init__(self, incoming):
        self.reader = io.BytesIO(incoming)
        self.sent = b""

    def settimeout(self, value):
        pass

    def makefile(self, mode):
        return self.reader

    def sendall(self, data):
        self.sent += data

    def shutdown(self, how):
        pass

    def close(self):
        pass


def frame(kind, command_id, body=b""):
    return ("%s %d %d\n" % (kind, command_id, len(body))).encode("ascii") + body


class REPLClientTests(unittest.TestCase):
    def test_successful_framed_exchange(self):
        fake = FakeSocket(
            frame("HELLO", 0, b"server-ready")
            + frame("RESULT", 1, b"safe result")
            + frame("END", 1)
        )
        events = []
        client = REPLClient()
        client.set_observer(lambda event, details: events.append((event, details)))
        with mock.patch("ai_assistant.repl_client.socket.create_connection",
                        return_value=fake):
            self.assertEqual(client.request("print(1)"), "safe result")
        self.assertEqual([event for event, _ in events], ["START", "END"])
        self.assertEqual(events[0][1]["command_bytes"], 8)
        self.assertEqual(events[1][1]["response_bytes"], 11)
        self.assertNotIn("print(1)", repr(events))
        self.assertIn(b"COMMAND 1 8\nprint(1)", fake.sent)
        client.close()

    def test_error_frame_is_not_reported_as_success(self):
        fake = FakeSocket(
            frame("HELLO", 0)
            + frame("ERROR", 1, b"NameError")
            + frame("END", 1)
        )
        events = []
        client = REPLClient()
        client.set_observer(lambda event, details: events.append((event, details)))
        with mock.patch("ai_assistant.repl_client.socket.create_connection",
                        return_value=fake):
            with self.assertRaises(REPLError):
                client.request("broken()")
        self.assertEqual([event for event, _ in events], ["START", "ERROR"])
        self.assertEqual(events[-1][1]["error"], "REPLError")

    def test_reconnect_resets_command_sequence_for_new_session(self):
        first = FakeSocket(
            frame("HELLO", 0)
            + frame("ERROR", 1, b"temporary disconnect")
            + frame("END", 1)
        )
        second = FakeSocket(
            frame("HELLO", 0)
            + frame("RESULT", 1, b"reconnected")
            + frame("END", 1)
        )
        client = REPLClient()
        with mock.patch("ai_assistant.repl_client.socket.create_connection",
                        side_effect=[first, second]):
            with self.assertRaises(REPLError):
                client.request("first()")
            self.assertEqual(client.request("second()"), "reconnected")
        self.assertIn(b"COMMAND 1 8\nsecond()", second.sent)
        client.close()

    def test_oversized_frame_is_rejected_before_read(self):
        fake = FakeSocket(frame("HELLO", 0) + b"RESULT 1 999999\n")
        client = REPLClient(max_response_bytes=128)
        with mock.patch("ai_assistant.repl_client.socket.create_connection",
                        return_value=fake):
            with self.assertRaises(REPLError):
                client.request("x")


if __name__ == "__main__":
    unittest.main()
