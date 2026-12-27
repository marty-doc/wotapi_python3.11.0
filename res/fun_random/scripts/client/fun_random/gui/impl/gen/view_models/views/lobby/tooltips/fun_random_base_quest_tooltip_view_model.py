# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/tooltips/fun_random_base_quest_tooltip_view_model.py
from frameworks.wulf import ViewModel

class FunRandomBaseQuestTooltipViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(FunRandomBaseQuestTooltipViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getAssetsPointer(self):
        return self._getString(0)

    def setAssetsPointer(self, value):
        self._setString(0, value)
        return

    def getStatusTimer(self):
        return self._getNumber(1)

    def setStatusTimer(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(FunRandomBaseQuestTooltipViewModel, self)._initialize()
        self._addStringProperty('assetsPointer', 'undefined')
        self._addNumberProperty('statusTimer', -1)
        return
