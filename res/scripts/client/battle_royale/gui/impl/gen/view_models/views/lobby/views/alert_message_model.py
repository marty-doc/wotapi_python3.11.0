# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/alert_message_model.py
from enum import Enum
from frameworks.wulf import Map, ViewModel

class AlertType(Enum):
    NONE = 'none'
    CEASEFIRECURRENTSERVER = 'ceasefireCurrentServer'
    CEASEFIREALLSERVERS = 'ceasefireAllServers'
    MODEISUNAVAILABLE = 'modeIsUnavailable'
    MODEISFINISHED = 'modeIsFinished'


class AlertMessageModel(ViewModel):
    __slots__ = ('onChangeServer', )

    def __init__(self, properties=2, commands=1):
        super(AlertMessageModel, self).__init__(properties=properties, commands=commands)
        return

    def getAlertType(self):
        return AlertType(self._getString(0))

    def setAlertType(self, value):
        self._setString(0, value.value)
        return

    def getBattleSchedule(self):
        return self._getMap(1)

    def setBattleSchedule(self, value):
        self._setMap(1, value)
        return

    @staticmethod
    def getBattleScheduleType():
        return (unicode, unicode)

    def _initialize(self):
        super(AlertMessageModel, self)._initialize()
        self._addStringProperty('alertType', AlertType.NONE.value)
        self._addMapProperty('battleSchedule', Map(unicode, unicode))
        self.onChangeServer = self._addCommand('onChangeServer')
        return
