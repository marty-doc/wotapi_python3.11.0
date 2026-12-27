# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/nation_change/nation_change_tankman_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class NationChangeTankmanModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=6, commands=0):
        super(NationChangeTankmanModel, self).__init__(properties=properties, commands=commands)
        return

    def getImage(self):
        return self._getResource(0)

    def setImage(self, value):
        self._setResource(0, value)
        return

    def getInvID(self):
        return self._getNumber(1)

    def setInvID(self, value):
        self._setNumber(1, value)
        return

    def getIsSimpleTooltip(self):
        return self._getBool(2)

    def setIsSimpleTooltip(self, value):
        self._setBool(2, value)
        return

    def getSimpleTooltipHeader(self):
        return self._getString(3)

    def setSimpleTooltipHeader(self, value):
        self._setString(3, value)
        return

    def getSimpleTooltipBody(self):
        return self._getString(4)

    def setSimpleTooltipBody(self, value):
        self._setString(4, value)
        return

    def getIsDog(self):
        return self._getBool(5)

    def setIsDog(self, value):
        self._setBool(5, value)
        return

    def _initialize(self):
        super(NationChangeTankmanModel, self)._initialize()
        self._addResourceProperty('image', R.invalid())
        self._addNumberProperty('invID', 0)
        self._addBoolProperty('isSimpleTooltip', False)
        self._addStringProperty('simpleTooltipHeader', '')
        self._addStringProperty('simpleTooltipBody', '')
        self._addBoolProperty('isDog', False)
        return
