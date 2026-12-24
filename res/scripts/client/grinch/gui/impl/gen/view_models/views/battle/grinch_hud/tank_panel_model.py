# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud/tank_panel_model.py
from frameworks.wulf import ViewModel

class TankPanelModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=9, commands=0):
        super(TankPanelModel, self).__init__(properties=properties, commands=commands)
        return

    def getSpeed(self):
        return self._getNumber(0)

    def setSpeed(self, value):
        self._setNumber(0, value)
        return

    def getHealth(self):
        return self._getNumber(1)

    def setHealth(self, value):
        self._setNumber(1, value)
        return

    def getMaxHealth(self):
        return self._getNumber(2)

    def setMaxHealth(self, value):
        self._setNumber(2, value)
        return

    def getLeftTrackDestroyed(self):
        return self._getBool(3)

    def setLeftTrackDestroyed(self, value):
        self._setBool(3, value)
        return

    def getRightTrackDestroyed(self):
        return self._getBool(4)

    def setRightTrackDestroyed(self, value):
        self._setBool(4, value)
        return

    def getRageMode(self):
        return self._getBool(5)

    def setRageMode(self, value):
        self._setBool(5, value)
        return

    def getIsUndead(self):
        return self._getBool(6)

    def setIsUndead(self, value):
        self._setBool(6, value)
        return

    def getIsTargeted(self):
        return self._getBool(7)

    def setIsTargeted(self, value):
        self._setBool(7, value)
        return

    def getIsChased(self):
        return self._getBool(8)

    def setIsChased(self, value):
        self._setBool(8, value)
        return

    def _initialize(self):
        super(TankPanelModel, self)._initialize()
        self._addNumberProperty('speed', 0)
        self._addNumberProperty('health', 0)
        self._addNumberProperty('maxHealth', 0)
        self._addBoolProperty('leftTrackDestroyed', False)
        self._addBoolProperty('rightTrackDestroyed', False)
        self._addBoolProperty('rageMode', False)
        self._addBoolProperty('isUndead', False)
        self._addBoolProperty('isTargeted', False)
        self._addBoolProperty('isChased', False)
        return
