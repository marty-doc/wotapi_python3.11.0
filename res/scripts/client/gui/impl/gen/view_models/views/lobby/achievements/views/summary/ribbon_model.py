# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/summary/ribbon_model.py
from frameworks.wulf import ViewModel

class RibbonModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(RibbonModel, self).__init__(properties=properties, commands=commands)
        return

    def getId(self):
        return self._getNumber(0)

    def setId(self, value):
        self._setNumber(0, value)
        return

    def getImage(self):
        return self._getString(1)

    def setImage(self, value):
        self._setString(1, value)
        return

    def getIcon(self):
        return self._getString(2)

    def setIcon(self, value):
        self._setString(2, value)
        return

    def _initialize(self):
        super(RibbonModel, self)._initialize()
        self._addNumberProperty('id', 0)
        self._addStringProperty('image', '')
        self._addStringProperty('icon', '')
        return
