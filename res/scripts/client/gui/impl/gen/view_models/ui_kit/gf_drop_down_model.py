# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/ui_kit/gf_drop_down_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.ui_kit.gf_drop_down_item import GfDropDownItem

class GfDropDownModel(ViewModel):
    __slots__ = ('onChange', )

    def __init__(self, properties=3, commands=1):
        super(GfDropDownModel, self).__init__(properties=properties, commands=commands)
        return

    def getItems(self):
        return self._getArray(0)

    def setItems(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getItemsType():
        return GfDropDownItem

    def getSelected(self):
        return self._getArray(1)

    def setSelected(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getSelectedType():
        return unicode

    def getMultiple(self):
        return self._getBool(2)

    def setMultiple(self, value):
        self._setBool(2, value)
        return

    def _initialize(self):
        super(GfDropDownModel, self)._initialize()
        self._addArrayProperty('items', Array())
        self._addArrayProperty('selected', Array())
        self._addBoolProperty('multiple', False)
        self.onChange = self._addCommand('onChange')
        return
