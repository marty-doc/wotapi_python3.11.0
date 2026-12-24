# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/mapbox/map_model.py
from frameworks.wulf import ViewModel

class MapModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=7, commands=0):
        super(MapModel, self).__init__(properties=properties, commands=commands)
        return

    def getMapName(self):
        return self._getString(0)

    def setMapName(self, value):
        self._setString(0, value)
        return

    def getMapBattles(self):
        return self._getNumber(1)

    def setMapBattles(self, value):
        self._setNumber(1, value)
        return

    def getMapBattlesPlayed(self):
        return self._getNumber(2)

    def setMapBattlesPlayed(self, value):
        self._setNumber(2, value)
        return

    def getMapSurveyPassed(self):
        return self._getBool(3)

    def setMapSurveyPassed(self, value):
        self._setBool(3, value)
        return

    def getRating(self):
        return self._getNumber(4)

    def setRating(self, value):
        self._setNumber(4, value)
        return

    def getIsBubble(self):
        return self._getBool(5)

    def setIsBubble(self, value):
        self._setBool(5, value)
        return

    def getIsSpecial(self):
        return self._getBool(6)

    def setIsSpecial(self, value):
        self._setBool(6, value)
        return

    def _initialize(self):
        super(MapModel, self)._initialize()
        self._addStringProperty('mapName', '')
        self._addNumberProperty('mapBattles', 0)
        self._addNumberProperty('mapBattlesPlayed', 0)
        self._addBoolProperty('mapSurveyPassed', False)
        self._addNumberProperty('rating', 0)
        self._addBoolProperty('isBubble', False)
        self._addBoolProperty('isSpecial', False)
        return
