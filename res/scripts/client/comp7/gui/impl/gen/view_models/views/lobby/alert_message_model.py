# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/alert_message_model.py
from enum import Enum
from frameworks.wulf import Array, ViewModel

class State(Enum):
    NONE = 'none'
    BAN = 'ban'
    PREANNOUNCE = 'preannounce'
    NOVEHICLES = 'noVehicles'
    NOTENOUGHVEHICLES = 'notEnoughVehicles'
    QUALIFICATION = 'qualification'
    CEASEFIREAVAILABLE = 'ceasefireAvailable'
    CEASEFIREUNAVAILABLE = 'ceasefireUnavailable'
    MODEOFFLINE = 'modeOffline'
    SEASONEND = 'seasonEnd'


class AlertMessageModel(ViewModel):
    __slots__ = ('onClick', )

    def __init__(self, properties=5, commands=1):
        super(AlertMessageModel, self).__init__(properties=properties, commands=commands)
        return

    def getState(self):
        return State(self._getString(0))

    def setState(self, value):
        self._setString(0, value.value)
        return

    def getBanTimeleftInSeconds(self):
        return self._getNumber(1)

    def setBanTimeleftInSeconds(self, value):
        self._setNumber(1, value)
        return

    def getStartEventDateTime(self):
        return self._getString(2)

    def setStartEventDateTime(self, value):
        self._setString(2, value)
        return

    def getLevels(self):
        return self._getArray(3)

    def setLevels(self, value):
        self._setArray(3, value)
        return

    @staticmethod
    def getLevelsType():
        return int

    def getMinVehiclesRequired(self):
        return self._getNumber(4)

    def setMinVehiclesRequired(self, value):
        self._setNumber(4, value)
        return

    def _initialize(self):
        super(AlertMessageModel, self)._initialize()
        self._addStringProperty('state')
        self._addNumberProperty('banTimeleftInSeconds', 0)
        self._addStringProperty('startEventDateTime', '')
        self._addArrayProperty('levels', Array())
        self._addNumberProperty('minVehiclesRequired', 0)
        self.onClick = self._addCommand('onClick')
        return
