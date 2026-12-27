# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/setup_tab_model.py
from frameworks.wulf import ViewModel

class SetupTabModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(SetupTabModel, self).__init__(properties=properties, commands=commands)
        return

    def getName(self):
        return self._getString(0)

    def setName(self, value):
        self._setString(0, value)
        return

    def getNewItemsCount(self):
        return self._getNumber(1)

    def setNewItemsCount(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(SetupTabModel, self)._initialize()
        self._addStringProperty('name', '')
        self._addNumberProperty('newItemsCount', 0)
        return
