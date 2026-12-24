# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: open_bundle/scripts/client/open_bundle/gui/impl/gen/view_models/views/lobby/tooltips/step_model.py
from frameworks.wulf import Array, ViewModel
from open_bundle.gui.impl.gen.view_models.views.lobby.bonus_model import BonusModel

class StepModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(StepModel, self).__init__(properties=properties, commands=commands)
        return

    def getStepNumber(self):
        return self._getNumber(0)

    def setStepNumber(self, value):
        self._setNumber(0, value)
        return

    def getFixedRewards(self):
        return self._getArray(1)

    def setFixedRewards(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getFixedRewardsType():
        return BonusModel

    def _initialize(self):
        super(StepModel, self)._initialize()
        self._addNumberProperty('stepNumber', 0)
        self._addArrayProperty('fixedRewards', Array())
        return
