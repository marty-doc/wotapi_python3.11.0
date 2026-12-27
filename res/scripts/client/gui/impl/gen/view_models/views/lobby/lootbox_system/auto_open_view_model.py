# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/auto_open_view_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.lootbox_system.reward_row_model import RewardRowModel

class AutoOpenViewModel(ViewModel):
    __slots__ = ('onClose', 'onPreview')

    def __init__(self, properties=3, commands=2):
        super(AutoOpenViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getEventName(self):
        return self._getString(0)

    def setEventName(self, value):
        self._setString(0, value)
        return

    def getBoxesQuantity(self):
        return self._getNumber(1)

    def setBoxesQuantity(self, value):
        self._setNumber(1, value)
        return

    def getRewardRows(self):
        return self._getArray(2)

    def setRewardRows(self, value):
        self._setArray(2, value)
        return

    @staticmethod
    def getRewardRowsType():
        return RewardRowModel

    def _initialize(self):
        super(AutoOpenViewModel, self)._initialize()
        self._addStringProperty('eventName', '')
        self._addNumberProperty('boxesQuantity', 0)
        self._addArrayProperty('rewardRows', Array())
        self.onClose = self._addCommand('onClose')
        self.onPreview = self._addCommand('onPreview')
        return
