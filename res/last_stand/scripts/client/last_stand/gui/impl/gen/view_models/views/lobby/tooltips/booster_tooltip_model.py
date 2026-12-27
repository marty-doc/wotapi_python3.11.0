# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/tooltips/booster_tooltip_model.py
from frameworks.wulf import ViewModel

class BoosterTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(BoosterTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getBooster(self):
        return self._getString(0)

    def setBooster(self, value):
        self._setString(0, value)
        return

    def getBody(self):
        return self._getString(1)

    def setBody(self, value):
        self._setString(1, value)
        return

    def getActivated(self):
        return self._getBool(2)

    def setActivated(self, value):
        self._setBool(2, value)
        return

    def _initialize(self):
        super(BoosterTooltipModel, self)._initialize()
        self._addStringProperty('booster', '')
        self._addStringProperty('body', '')
        self._addBoolProperty('activated', False)
        return
