# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/Lib/Crypto/Random/__init__.py
__revision__ = '$Id$'
__all__ = ['new', '_UserFriendlyRNG', 'OSRNG', 'Fortuna']
import OSRNG, Fortuna
from Crypto.Random import _UserFriendlyRNG

def new(*args, **kwargs):
    return _UserFriendlyRNG.new(*args, **kwargs)


def atfork():
    _UserFriendlyRNG.reinit()
    return


def get_random_bytes(n):
    return _UserFriendlyRNG.get_random_bytes(n)
