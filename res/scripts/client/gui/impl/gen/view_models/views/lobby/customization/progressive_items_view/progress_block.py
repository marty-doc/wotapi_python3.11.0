# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/customization/progressive_items_view/progress_block.py
from frameworks.wulf import ViewModel

class ProgressBlock(ViewModel):
    __slots__ = ()
    PB_EMPTY = 'empty'
    PB_DISCRETE = 'discrete'
    PB_PLAIN = 'plain'

    def __init__(self, properties=5, commands=0):
        super(ProgressBlock, self).__init__(properties=properties, commands=commands)
        return

    def getProgressBarType(self):
        return self._getString(0)

    def setProgressBarType(self, value):
        self._setString(0, value)
        return

    def getHideProgressBarAndString(self):
        return self._getBool(1)

    def setHideProgressBarAndString(self, value):
        self._setBool(1, value)
        return

    def getUnlockCondition(self):
        return self._getString(2)

    def setUnlockCondition(self, value):
        self._setString(2, value)
        return

    def getProgressionVal(self):
        return self._getNumber(3)

    def setProgressionVal(self, value):
        self._setNumber(3, value)
        return

    def getMaxProgressionVal(self):
        return self._getNumber(4)

    def setMaxProgressionVal(self, value):
        self._setNumber(4, value)
        return

    def _initialize(self):
        super(ProgressBlock, self)._initialize()
        self._addStringProperty('progressBarType', 'PB_EMPTY')
        self._addBoolProperty('hideProgressBarAndString', False)
        self._addStringProperty('unlockCondition', '')
        self._addNumberProperty('progressionVal', 0)
        self._addNumberProperty('maxProgressionVal', 0)
        return
