# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/SituationIndicatorsMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class SituationIndicatorsMeta(BaseDAAPIComponent):

    def as_setPerksS(self, items):
        if self._isDAAPIInited():
            return self.flashObject.as_setPerks(items)
        return

    def as_updatePerkS(self, perkName, state, duration, lifeTime):
        if self._isDAAPIInited():
            return self.flashObject.as_updatePerk(perkName, state, duration, lifeTime)
        return

    def as_setWeatherS(self, items):
        if self._isDAAPIInited():
            return self.flashObject.as_setWeather(items)
        return

    def as_updateWeatherS(self, weatherName, state, toolTip):
        if self._isDAAPIInited():
            return self.flashObject.as_updateWeather(weatherName, state, toolTip)
        return

    def as_clearPanelS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_clearPanel()
        return

    def as_replayPauseS(self, isPaused):
        if self._isDAAPIInited():
            return self.flashObject.as_replayPause(isPaused)
        return
