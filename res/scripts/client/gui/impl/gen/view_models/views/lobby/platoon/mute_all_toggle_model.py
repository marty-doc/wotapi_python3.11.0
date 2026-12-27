# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/platoon/mute_all_toggle_model.py
from frameworks.wulf import ViewModel

class MuteAllToggleModel(ViewModel):
    __slots__ = ('onClick', )

    def __init__(self, properties=4, commands=1):
        super(MuteAllToggleModel, self).__init__(properties=properties, commands=commands)
        return

    def getTooltipHeader(self):
        return self._getString(0)

    def setTooltipHeader(self, value):
        self._setString(0, value)
        return

    def getTooltipBody(self):
        return self._getString(1)

    def setTooltipBody(self, value):
        self._setString(1, value)
        return

    def getIsSelected(self):
        return self._getBool(2)

    def setIsSelected(self, value):
        self._setBool(2, value)
        return

    def getIsVisible(self):
        return self._getBool(3)

    def setIsVisible(self, value):
        self._setBool(3, value)
        return

    def _initialize(self):
        super(MuteAllToggleModel, self)._initialize()
        self._addStringProperty('tooltipHeader', '')
        self._addStringProperty('tooltipBody', '')
        self._addBoolProperty('isSelected', False)
        self._addBoolProperty('isVisible', True)
        self.onClick = self._addCommand('onClick')
        return
