# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_sack_random_reward_tooltip_model.py
from frameworks.wulf import ViewModel

class HoSackRandomRewardTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(HoSackRandomRewardTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getResourceType(self):
        return self._getString(0)

    def setResourceType(self, value):
        self._setString(0, value)
        return

    def _initialize(self):
        super(HoSackRandomRewardTooltipModel, self)._initialize()
        self._addStringProperty('resourceType', '')
        return
