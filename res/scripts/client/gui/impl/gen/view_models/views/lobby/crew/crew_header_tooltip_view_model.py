# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/crew_header_tooltip_view_model.py
from gui.impl.gen.view_models.views.lobby.crew.idle_crew_bonus import IdleCrewBonus

class CrewHeaderTooltipViewModel(IdleCrewBonus):
    __slots__ = ()

    def __init__(self, properties=5, commands=0):
        super(CrewHeaderTooltipViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getBonusXpPerFiveMinutes(self):
        return self._getNumber(1)

    def setBonusXpPerFiveMinutes(self, value):
        self._setNumber(1, value)
        return

    def getVehicleName(self):
        return self._getString(2)

    def setVehicleName(self, value):
        self._setString(2, value)
        return

    def getVehicleType(self):
        return self._getString(3)

    def setVehicleType(self, value):
        self._setString(3, value)
        return

    def getVehicleLvl(self):
        return self._getString(4)

    def setVehicleLvl(self, value):
        self._setString(4, value)
        return

    def _initialize(self):
        super(CrewHeaderTooltipViewModel, self)._initialize()
        self._addNumberProperty('bonusXpPerFiveMinutes', 50)
        self._addStringProperty('vehicleName', '')
        self._addStringProperty('vehicleType', '')
        self._addStringProperty('vehicleLvl', '')
        return
