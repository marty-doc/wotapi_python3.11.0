# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/crew_banner_widget_model.py
from frameworks.wulf import ViewModel

class CrewBannerWidgetModel(ViewModel):
    __slots__ = ('onReset', 'onFill')

    def __init__(self, properties=3, commands=2):
        super(CrewBannerWidgetModel, self).__init__(properties=properties, commands=commands)
        return

    def getSecondsLeft(self):
        return self._getNumber(0)

    def setSecondsLeft(self, value):
        self._setNumber(0, value)
        return

    def getIsFillDisabled(self):
        return self._getBool(1)

    def setIsFillDisabled(self, value):
        self._setBool(1, value)
        return

    def getIsResetDisabled(self):
        return self._getBool(2)

    def setIsResetDisabled(self, value):
        self._setBool(2, value)
        return

    def _initialize(self):
        super(CrewBannerWidgetModel, self)._initialize()
        self._addNumberProperty('secondsLeft', 0)
        self._addBoolProperty('isFillDisabled', False)
        self._addBoolProperty('isResetDisabled', False)
        self.onReset = self._addCommand('onReset')
        self.onFill = self._addCommand('onFill')
        return
