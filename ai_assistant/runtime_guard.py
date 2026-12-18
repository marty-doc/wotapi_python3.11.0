"""Startup checks for the supported external research runtime."""
from __future__ import annotations

import struct
import sys


def validate_runtime():
    if sys.version_info[:2] != (3, 11):
        raise RuntimeError(
            "WoT API Browser requires Python 3.11.x; current runtime is %s."
            % sys.version.split()[0]
        )
    bits = struct.calcsize("P") * 8
    if bits != 64:
        raise RuntimeError(
            "WoT API Browser requires 64-bit Python 3.11; current process is %d-bit."
            % bits
        )
    return {"python": sys.version.split()[0], "bits": bits}
