# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/common/tutorial/effect_model.py
from frameworks.wulf import ViewModel

class EffectModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(EffectModel, self).__init__(properties=properties, commands=commands)
        return

    def getViewId(self):
        return self._getString(0)

    def setViewId(self, value):
        self._setString(0, value)
        return

    def getComponentId(self):
        return self._getString(1)

    def setComponentId(self, value):
        self._setString(1, value)
        return

    def getType(self):
        return self._getString(2)

    def setType(self, value):
        self._setString(2, value)
        return

    def getBuilder(self):
        return self._getString(3)

    def setBuilder(self, value):
        self._setString(3, value)
        return

    def _initialize(self):
        super(EffectModel, self)._initialize()
        self._addStringProperty('viewId', '')
        self._addStringProperty('componentId', '')
        self._addStringProperty('type', '')
        self._addStringProperty('builder', '')
        return
