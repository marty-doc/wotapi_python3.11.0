# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/gui/battle_hints/newbie_battle_hints_controller.py
from __future__ import absolute_import
import typing

class INewbieBattleHintsController(object):

    def fini(self):
        raise NotImplementedError
        return

    def isEnabled(self):
        raise NotImplementedError
        return

    def isUserSettingEnabled(self):
        raise NotImplementedError
        return

    def getDisplayCount(self, uniqueName):
        raise NotImplementedError
        return

    def resetHistory(self):
        raise NotImplementedError
        return
