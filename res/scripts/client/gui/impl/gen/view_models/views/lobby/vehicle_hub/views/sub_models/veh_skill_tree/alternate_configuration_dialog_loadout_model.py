# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree/alternate_configuration_dialog_loadout_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class LoadoutType(Enum):
    SHELLSCONSUMABLESSWITCH = 'shellsConsumablesSwitch'
    OPTDEVBOOSTERSSWITCH = 'optDevBoostersSwitch'


class AlternateConfigurationDialogLoadoutModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(AlternateConfigurationDialogLoadoutModel, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return LoadoutType(self._getString(0))

    def setType(self, value):
        self._setString(0, value.value)
        return

    def getIconName(self):
        return self._getString(1)

    def setIconName(self, value):
        self._setString(1, value)
        return

    def getIsSelected(self):
        return self._getBool(2)

    def setIsSelected(self, value):
        self._setBool(2, value)
        return

    def _initialize(self):
        super(AlternateConfigurationDialogLoadoutModel, self)._initialize()
        self._addStringProperty('type')
        self._addStringProperty('iconName', '')
        self._addBoolProperty('isSelected', False)
        return
