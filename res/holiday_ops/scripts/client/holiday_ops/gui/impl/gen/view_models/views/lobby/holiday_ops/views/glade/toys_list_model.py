# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/glade/toys_list_model.py
from frameworks.wulf import Array, ViewModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.glade.toy_model import ToyModel

class ToysListModel(ViewModel):
    __slots__ = ('onApplySelection', 'onListClose', 'onAllToysSeen')

    def __init__(self, properties=2, commands=3):
        super(ToysListModel, self).__init__(properties=properties, commands=commands)
        return

    def getToys(self):
        return self._getArray(0)

    def setToys(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getToysType():
        return ToyModel

    def getType(self):
        return self._getString(1)

    def setType(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(ToysListModel, self)._initialize()
        self._addArrayProperty('toys', Array())
        self._addStringProperty('type', '')
        self.onApplySelection = self._addCommand('onApplySelection')
        self.onListClose = self._addCommand('onListClose')
        self.onAllToysSeen = self._addCommand('onAllToysSeen')
        return
