# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/opt_devices_preset_slot_model.py
from gui.impl.gen.view_models.views.lobby.easy_tank_equip.common.slot_info_model import SlotInfoModel
from gui.impl.gen.view_models.views.lobby.tank_setup.common.opt_device_ammunition_slot import OptDeviceAmmunitionSlot

class OptDevicesPresetSlotModel(OptDeviceAmmunitionSlot):
    __slots__ = ()

    def __init__(self, properties=18, commands=0):
        super(OptDevicesPresetSlotModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def info(self):
        return self._getViewModel(17)

    @staticmethod
    def getInfoType():
        return SlotInfoModel

    def _initialize(self):
        super(OptDevicesPresetSlotModel, self)._initialize()
        self._addViewModelProperty('info', SlotInfoModel())
        return
