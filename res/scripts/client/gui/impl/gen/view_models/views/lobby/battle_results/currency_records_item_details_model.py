# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_details_model.py
from frameworks.wulf import ViewModel

class CurrencyRecordsItemDetailsModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(CurrencyRecordsItemDetailsModel, self).__init__(properties=properties, commands=commands)
        return

    def getItemName(self):
        return self._getString(0)

    def setItemName(self, value):
        self._setString(0, value)
        return

    def getItemValue(self):
        return self._getString(1)

    def setItemValue(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(CurrencyRecordsItemDetailsModel, self)._initialize()
        self._addStringProperty('itemName', '')
        self._addStringProperty('itemValue', '')
        return
