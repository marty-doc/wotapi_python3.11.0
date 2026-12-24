# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/account_completion/utils/decorators.py
from functools import wraps
from wg_async import wg_async, wg_await, delay
from helpers import dependency
from skeletons.gui.game_control import IOverlayController
_WAITING_DELAY = 0.001

def waitShowOverlay(func):

    @wraps(func)
    @wg_async
    def _wrapper(*args, **kwargs):
        overlay = dependency.instance(IOverlayController)
        yield wg_await(overlay.waitShow())
        yield wg_await(delay(_WAITING_DELAY))
        func(*args, **kwargs)
        return

    return _wrapper
