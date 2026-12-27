# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/common/fun_random_infinite_progression_condition.py
from fun_random.gui.impl.gen.view_models.views.lobby.common.fun_random_progression_condition import FunRandomProgressionCondition

class FunRandomInfiniteProgressionCondition(FunRandomProgressionCondition):
    __slots__ = ()

    def __init__(self, properties=10, commands=0):
        super(FunRandomInfiniteProgressionCondition, self).__init__(properties=properties, commands=commands)
        return

    def getCompleteCount(self):
        return self._getNumber(8)

    def setCompleteCount(self, value):
        self._setNumber(8, value)
        return

    def getPrevCompleteCount(self):
        return self._getNumber(9)

    def setPrevCompleteCount(self, value):
        self._setNumber(9, value)
        return

    def _initialize(self):
        super(FunRandomInfiniteProgressionCondition, self)._initialize()
        self._addNumberProperty('completeCount', -1)
        self._addNumberProperty('prevCompleteCount', -1)
        return
