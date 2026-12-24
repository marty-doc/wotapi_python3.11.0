# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/gui/battle_hints/battle_hints_overlap_controller.py
from __future__ import absolute_import
import typing
if typing.TYPE_CHECKING:
    from gui.battle_control.controllers.battle_hints.queues import BattleHint

class IBattleHintsOverlapController(object):

    def fini(self):
        raise NotImplementedError
        return

    def hintShown(self, battleHint):
        raise NotImplementedError
        return

    def hintHidden(self):
        raise NotImplementedError
        return
