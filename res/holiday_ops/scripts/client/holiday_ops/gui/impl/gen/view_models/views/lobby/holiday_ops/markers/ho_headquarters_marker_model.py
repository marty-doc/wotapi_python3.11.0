# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/markers/ho_headquarters_marker_model.py
from frameworks.wulf import ViewModel

class HoHeadquartersMarkerModel(ViewModel):
    __slots__ = ('onAnimationEnd', )

    def __init__(self, properties=7, commands=1):
        super(HoHeadquartersMarkerModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsFriendHangar(self):
        return self._getBool(0)

    def setIsFriendHangar(self, value):
        self._setBool(0, value)
        return

    def getSacksCount(self):
        return self._getNumber(1)

    def setSacksCount(self, value):
        self._setNumber(1, value)
        return

    def getIsVisible(self):
        return self._getBool(2)

    def setIsVisible(self, value):
        self._setBool(2, value)
        return

    def getIsLobby(self):
        return self._getBool(3)

    def setIsLobby(self, value):
        self._setBool(3, value)
        return

    def getIsHangarReady(self):
        return self._getBool(4)

    def setIsHangarReady(self, value):
        self._setBool(4, value)
        return

    def getSyncInitiator(self):
        return self._getNumber(5)

    def setSyncInitiator(self, value):
        self._setNumber(5, value)
        return

    def getLevelState(self):
        return self._getString(6)

    def setLevelState(self, value):
        self._setString(6, value)
        return

    def _initialize(self):
        super(HoHeadquartersMarkerModel, self)._initialize()
        self._addBoolProperty('isFriendHangar', False)
        self._addNumberProperty('sacksCount', 0)
        self._addBoolProperty('isVisible', True)
        self._addBoolProperty('isLobby', False)
        self._addBoolProperty('isHangarReady', False)
        self._addNumberProperty('syncInitiator', 0)
        self._addStringProperty('levelState', 'default')
        self.onAnimationEnd = self._addCommand('onAnimationEnd')
        return
