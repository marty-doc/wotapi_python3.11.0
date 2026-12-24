# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/battle_loading.py
from __future__ import absolute_import
from grinch.skeletons.battle_controller import IGrinchController
from gui.Scaleform.daapi.view.battle.shared.battle_loading import BattleLoading
from helpers import dependency

class GrinchBattleLoading(BattleLoading):
    _grinchController = dependency.descriptor(IGrinchController)

    def _populate(self):
        super(GrinchBattleLoading, self)._populate()
        self.as_setTipS(self._grinchController.prbHintManager.getHintText())
        self._grinchController.prbHintManager.incrementIndexes()
        return

    def invalidateArenaInfo(self):
        return

    def _setTipsInfo(self):
        return

    def _addArenaTypeData(self):
        return
