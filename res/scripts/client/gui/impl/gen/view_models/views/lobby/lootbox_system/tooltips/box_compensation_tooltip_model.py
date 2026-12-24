# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/box_compensation_tooltip_model.py
from frameworks.wulf import ViewModel

class BoxCompensationTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(BoxCompensationTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getEventName(self):
        return self._getString(0)

    def setEventName(self, value):
        self._setString(0, value)
        return

    def getBoxesCountToGuaranteed(self):
        return self._getNumber(1)

    def setBoxesCountToGuaranteed(self, value):
        self._setNumber(1, value)
        return

    def getBoxCategory(self):
        return self._getString(2)

    def setBoxCategory(self, value):
        self._setString(2, value)
        return

    def _initialize(self):
        super(BoxCompensationTooltipModel, self)._initialize()
        self._addStringProperty('eventName', '')
        self._addNumberProperty('boxesCountToGuaranteed', 0)
        self._addStringProperty('boxCategory', '')
        return
