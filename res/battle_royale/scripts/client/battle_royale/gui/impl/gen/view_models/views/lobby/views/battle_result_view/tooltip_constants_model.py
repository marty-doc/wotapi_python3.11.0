# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/battle_result_view/tooltip_constants_model.py
from frameworks.wulf import ViewModel

class TooltipConstantsModel(ViewModel):
    __slots__ = ()
    ACHIEVEMENT_TOOLTIP = 'battleStatsAchievementData'
    QUEST_COMPLETE_TOOLTIP = 'QuestCompletedTooltip'
    BONUS_TOOLTIP = 'bonusTooltip'

    def __init__(self, properties=0, commands=0):
        super(TooltipConstantsModel, self).__init__(properties=properties, commands=commands)
        return

    def _initialize(self):
        super(TooltipConstantsModel, self)._initialize()
        return
