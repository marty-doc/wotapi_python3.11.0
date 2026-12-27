# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/impl/gen/view_models/views/lobby/views/header_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class ModeStatus(Enum):
    ALERT = 'alert'
    BATTLESELECTOR = 'battleSelector'


class HeaderModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(HeaderModel, self).__init__(properties=properties, commands=commands)
        return

    def getModeStatus(self):
        return ModeStatus(self._getString(0))

    def setModeStatus(self, value):
        self._setString(0, value.value)
        return

    def _initialize(self):
        super(HeaderModel, self)._initialize()
        self._addStringProperty('modeStatus', ModeStatus.BATTLESELECTOR.value)
        return
