# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/common/tutorial/triggers_model.py
from frameworks.wulf import Array, ViewModel

class TriggersModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(TriggersModel, self).__init__(properties=properties, commands=commands)
        return

    def getComponentId(self):
        return self._getString(0)

    def setComponentId(self, value):
        self._setString(0, value)
        return

    def getTriggers(self):
        return self._getArray(1)

    def setTriggers(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getTriggersType():
        return unicode

    def _initialize(self):
        super(TriggersModel, self)._initialize()
        self._addStringProperty('componentId', '')
        self._addArrayProperty('triggers', Array())
        return
