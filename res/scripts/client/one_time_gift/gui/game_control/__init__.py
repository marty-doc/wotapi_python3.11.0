# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: one_time_gift/scripts/client/one_time_gift/gui/game_control/__init__.py
from __future__ import absolute_import
from gui.shared.system_factory import registerGameControllers
from one_time_gift.skeletons.gui.game_control import IOneTimeGiftController
from one_time_gift.gui.game_control.one_time_gift_controller import OneTimeGiftController

def registerOneTimeGiftController():
    registerGameControllers([
     (
      IOneTimeGiftController, OneTimeGiftController, False)])
    return
