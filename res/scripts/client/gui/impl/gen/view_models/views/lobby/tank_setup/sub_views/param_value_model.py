# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/param_value_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class MechanicState(Enum):
    DEFAULT = ''
    ON = 'on'
    OFF = 'off'


class ParamValueModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(ParamValueModel, self).__init__(properties=properties, commands=commands)
        return

    def getValue(self):
        return self._getString(0)

    def setValue(self, value):
        self._setString(0, value)
        return

    def getMechanic(self):
        return self._getString(1)

    def setMechanic(self, value):
        self._setString(1, value)
        return

    def getState(self):
        return MechanicState(self._getString(2))

    def setState(self, value):
        self._setString(2, value.value)
        return

    def _initialize(self):
        super(ParamValueModel, self)._initialize()
        self._addStringProperty('value', '')
        self._addStringProperty('mechanic', '')
        self._addStringProperty('state')
        return
