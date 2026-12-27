# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_label_element_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class Types(Enum):
    IMAGE = 'image'
    TEXT = 'text'


class SlotLabelElementModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(SlotLabelElementModel, self).__init__(properties=properties, commands=commands)
        return

    def getContent(self):
        return self._getString(0)

    def setContent(self, value):
        self._setString(0, value)
        return

    def getType(self):
        return Types(self._getString(1))

    def setType(self, value):
        self._setString(1, value.value)
        return

    def getStyleJson(self):
        return self._getString(2)

    def setStyleJson(self, value):
        self._setString(2, value)
        return

    def _initialize(self):
        super(SlotLabelElementModel, self)._initialize()
        self._addStringProperty('content', '')
        self._addStringProperty('type')
        self._addStringProperty('styleJson', '')
        return
