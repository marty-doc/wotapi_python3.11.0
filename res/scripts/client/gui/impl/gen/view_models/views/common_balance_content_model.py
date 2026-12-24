# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/common_balance_content_model.py
from frameworks.wulf import ViewModel
from gui.impl.wrappers.user_list_model import UserListModel

class CommonBalanceContentModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(CommonBalanceContentModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def currency(self):
        return self._getViewModel(0)

    @staticmethod
    def getCurrencyType():
        return UserListModel

    def _initialize(self):
        super(CommonBalanceContentModel, self)._initialize()
        self._addViewModelProperty('currency', UserListModel())
        return
