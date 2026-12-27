# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/premium_quests_model.py
from frameworks.wulf import ViewModel

class PremiumQuestsModel(ViewModel):
    __slots__ = ('onClick', )

    def __init__(self, properties=2, commands=1):
        super(PremiumQuestsModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsEnabled(self):
        return self._getBool(0)

    def setIsEnabled(self, value):
        self._setBool(0, value)
        return

    def getCompletedMissionsCount(self):
        return self._getNumber(1)

    def setCompletedMissionsCount(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(PremiumQuestsModel, self)._initialize()
        self._addBoolProperty('isEnabled', True)
        self._addNumberProperty('completedMissionsCount', -1)
        self.onClick = self._addCommand('onClick')
        return
