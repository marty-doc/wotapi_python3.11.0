# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/winback/winback_umg_intro_view_model.py
from frameworks.wulf import ViewModel

class WinbackUmgIntroViewModel(ViewModel):
    __slots__ = ('onClose', )

    def __init__(self, properties=3, commands=1):
        super(WinbackUmgIntroViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getHasBattlePass(self):
        return self._getBool(0)

    def setHasBattlePass(self, value):
        self._setBool(0, value)
        return

    def getBackgroundPlugin(self):
        return self._getString(1)

    def setBackgroundPlugin(self, value):
        self._setString(1, value)
        return

    def getDailyQuestsPlugin(self):
        return self._getString(2)

    def setDailyQuestsPlugin(self, value):
        self._setString(2, value)
        return

    def _initialize(self):
        super(WinbackUmgIntroViewModel, self)._initialize()
        self._addBoolProperty('hasBattlePass', False)
        self._addStringProperty('backgroundPlugin', '')
        self._addStringProperty('dailyQuestsPlugin', '')
        self.onClose = self._addCommand('onClose')
        return
