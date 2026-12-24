# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/dialogs/sub_views/select_option_view_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.dialogs.sub_views.select_option_base_item_view_model import SelectOptionBaseItemViewModel

class SelectOptionViewModel(ViewModel):
    __slots__ = ('onClicked', )

    def __init__(self, properties=3, commands=1):
        super(SelectOptionViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getItems(self):
        return self._getArray(0)

    def setItems(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getItemsType():
        return SelectOptionBaseItemViewModel

    def getSelectedIndexes(self):
        return self._getArray(1)

    def setSelectedIndexes(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getSelectedIndexesType():
        return int

    def getMessage(self):
        return self._getString(2)

    def setMessage(self, value):
        self._setString(2, value)
        return

    def _initialize(self):
        super(SelectOptionViewModel, self)._initialize()
        self._addArrayProperty('items', Array())
        self._addArrayProperty('selectedIndexes', Array())
        self._addStringProperty('message', '')
        self.onClicked = self._addCommand('onClicked')
        return
