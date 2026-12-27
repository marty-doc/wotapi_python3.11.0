# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/tooltips/daily_reroll_tooltip_model.py
from frameworks.wulf import ViewModel

class DailyRerollTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(DailyRerollTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getTimeLeft(self):
        return self._getNumber(0)

    def setTimeLeft(self, value):
        self._setNumber(0, value)
        return

    def getRerollInterval(self):
        return self._getNumber(1)

    def setRerollInterval(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(DailyRerollTooltipModel, self)._initialize()
        self._addNumberProperty('timeLeft', 0)
        self._addNumberProperty('rerollInterval', 0)
        return
