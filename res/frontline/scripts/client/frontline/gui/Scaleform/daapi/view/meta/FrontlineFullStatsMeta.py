# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineFullStatsMeta.py
from gui.Scaleform.daapi.view.battle.shared.base_stats import StatsBase

class FrontlineFullStatsMeta(StatsBase):

    def as_initializeTextS(self, myLaneText, allLanesText):
        if self._isDAAPIInited():
            return self.flashObject.as_initializeText(myLaneText, allLanesText)
        return

    def as_setIsInteractiveS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setIsInteractive(value)
        return

    def as_setGeneralBonusS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setGeneralBonus(value)
        return
