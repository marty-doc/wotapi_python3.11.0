# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/easy_tank_equip/easy_tank_equip_helpers.py
import typing
from account_helpers import AccountSettings
from account_helpers.AccountSettings import EasyTankEquip
from helpers import dependency
from skeletons.gui.game_control import IEasyTankEquipController
if typing.TYPE_CHECKING:
    from gui.shared.gui_items.Vehicle import Vehicle

@dependency.replace_none_kwargs(easyTankEquipController=IEasyTankEquipController)
def isAvailableForVehicle(vehicle, easyTankEquipController=None):
    return vehicle is not None and vehicle.level >= easyTankEquipController.config.minVehicleLevel


def getEasyTankEquipSetting(settingName):
    return AccountSettings.getSettings(EasyTankEquip.EASY_TANK_EQUIP_SETTINGS).get(settingName)


def setEasyTankEquipSetting(settingName, settingValue):
    settings = AccountSettings.getSettings(EasyTankEquip.EASY_TANK_EQUIP_SETTINGS)
    settings.update({settingName: settingValue})
    AccountSettings.setSettings(EasyTankEquip.EASY_TANK_EQUIP_SETTINGS, settings)
    return
