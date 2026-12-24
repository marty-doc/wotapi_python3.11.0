# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/progression_qualification_model.py
from frameworks.wulf import Array
from comp7.gui.impl.gen.view_models.views.lobby.qualification_battle import QualificationBattle
from comp7.gui.impl.gen.view_models.views.lobby.qualification_model import QualificationModel

class ProgressionQualificationModel(QualificationModel):
    __slots__ = ('onRankRewardsPageOpen', )

    def __init__(self, properties=5, commands=1):
        super(ProgressionQualificationModel, self).__init__(properties=properties, commands=commands)
        return

    def getBattles(self):
        return self._getArray(4)

    def setBattles(self, value):
        self._setArray(4, value)
        return

    @staticmethod
    def getBattlesType():
        return QualificationBattle

    def _initialize(self):
        super(ProgressionQualificationModel, self)._initialize()
        self._addArrayProperty('battles', Array())
        self.onRankRewardsPageOpen = self._addCommand('onRankRewardsPageOpen')
        return
