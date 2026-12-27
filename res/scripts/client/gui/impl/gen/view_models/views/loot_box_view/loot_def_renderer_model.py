# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/loot_box_view/loot_def_renderer_model.py
from frameworks.wulf import ViewModel

class LootDefRendererModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=13, commands=0):
        super(LootDefRendererModel, self).__init__(properties=properties, commands=commands)
        return

    def getLabelStr(self):
        return self._getString(0)

    def setLabelStr(self, value):
        self._setString(0, value)
        return

    def getIcon(self):
        return self._getString(1)

    def setIcon(self, value):
        self._setString(1, value)
        return

    def getTooltipId(self):
        return self._getNumber(2)

    def setTooltipId(self, value):
        self._setNumber(2, value)
        return

    def getRendererType(self):
        return self._getString(3)

    def setRendererType(self, value):
        self._setString(3, value)
        return

    def getIsSmall(self):
        return self._getBool(4)

    def setIsSmall(self, value):
        self._setBool(4, value)
        return

    def getIsEpic(self):
        return self._getBool(5)

    def setIsEpic(self, value):
        self._setBool(5, value)
        return

    def getHasCompensation(self):
        return self._getBool(6)

    def setHasCompensation(self, value):
        self._setBool(6, value)
        return

    def getLabelAlign(self):
        return self._getString(7)

    def setLabelAlign(self, value):
        self._setString(7, value)
        return

    def getHighlightType(self):
        return self._getString(8)

    def setHighlightType(self, value):
        self._setString(8, value)
        return

    def getOverlayType(self):
        return self._getString(9)

    def setOverlayType(self, value):
        self._setString(9, value)
        return

    def getIsEnabled(self):
        return self._getBool(10)

    def setIsEnabled(self, value):
        self._setBool(10, value)
        return

    def getRewardName(self):
        return self._getString(11)

    def setRewardName(self, value):
        self._setString(11, value)
        return

    def getSpecialAlias(self):
        return self._getString(12)

    def setSpecialAlias(self, value):
        self._setString(12, value)
        return

    def _initialize(self):
        super(LootDefRendererModel, self)._initialize()
        self._addStringProperty('labelStr', '')
        self._addStringProperty('icon', '')
        self._addNumberProperty('tooltipId', 0)
        self._addStringProperty('rendererType', '')
        self._addBoolProperty('isSmall', False)
        self._addBoolProperty('isEpic', False)
        self._addBoolProperty('hasCompensation', False)
        self._addStringProperty('labelAlign', 'center')
        self._addStringProperty('highlightType', '')
        self._addStringProperty('overlayType', '')
        self._addBoolProperty('isEnabled', True)
        self._addStringProperty('rewardName', '')
        self._addStringProperty('specialAlias', '')
        return
