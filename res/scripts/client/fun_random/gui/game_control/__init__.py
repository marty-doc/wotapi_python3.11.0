# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/game_control/__init__.py
from __future__ import absolute_import
from fun_random.gui.game_control.awards_controller import FunProgressionQuestsHandler, FunRandomLootBoxAutoOpenHandler
from gui.shared.system_factory import registerAwardControllerHandler

def registerFunRandomAwardControllers():
    registerAwardControllerHandler(FunProgressionQuestsHandler)
    registerAwardControllerHandler(FunRandomLootBoxAutoOpenHandler)
    return
