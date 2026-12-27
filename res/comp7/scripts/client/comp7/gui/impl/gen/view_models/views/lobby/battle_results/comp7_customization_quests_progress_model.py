# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/battle_results/comp7_customization_quests_progress_model.py
from frameworks.wulf import Array, ViewModel
from comp7.gui.impl.gen.view_models.views.lobby.battle_results.comp7_customization_quest_progress_model import Comp7CustomizationQuestProgressModel

class Comp7CustomizationQuestsProgressModel(ViewModel):
    __slots__ = ()
    PATH = 'coui://comp7/gui/gameface/_dist/production/mono/plugins/lobby/customization_quests/customization_quests.js'

    def __init__(self, properties=1, commands=0):
        super(Comp7CustomizationQuestsProgressModel, self).__init__(properties=properties, commands=commands)
        return

    def getCustomizationQuests(self):
        return self._getArray(0)

    def setCustomizationQuests(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getCustomizationQuestsType():
        return Comp7CustomizationQuestProgressModel

    def _initialize(self):
        super(Comp7CustomizationQuestsProgressModel, self)._initialize()
        self._addArrayProperty('customizationQuests', Array())
        return
