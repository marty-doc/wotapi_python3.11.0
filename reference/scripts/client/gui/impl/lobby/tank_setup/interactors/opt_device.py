# Source Generated with Decompyle++
# File: opt_device.pyc (Python 2.7)

import typing
import adisp
from wg_async import wg_async, wg_await, await_callback
from BWUtil import AsyncReturn
from gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_setup_model import BaseSetupModel
from gui.impl.gen.view_models.views.lobby.tank_setup.tank_setup_constants import TankSetupConstants
from gui.impl.lobby.dialogs.auxiliary.buy_and_exchange_state_machine import BuyAndExchangeStateEnum
from gui.impl.lobby.tank_setup.interactors.base import BaseInteractor
from gui.impl.lobby.tank_setup.tank_setup_helper import NONE_ID
from gui.shared.event_dispatcher import showTankSetupExitConfirmDialog
from gui.shared.gui_items.items_actions import factory as ActionsFactory
if typing.TYPE_CHECKING:
    from gui.shared.gui_items.artefacts import OptionalDevice

class BaseOptDeviceInteractor(BaseInteractor):
    __slots__ = ()
    
    def getName(self):
        return TankSetupConstants.OPT_DEVICES

    
    def affectsTTC(self):
        return True

    affectsTTC = property(affectsTTC)
    
    def getInstalledLayout(self):
        return self.getItem().optDevices.installed

    
    def getCurrentLayout(self):
        return self.getItem().optDevices.layout

    
    def getSetupLayout(self):
        return self.getItem().optDevices.setupLayouts

    
    def getCurrentCategories(self, slotID):
        return self.getItem().optDevices.slots[slotID].categories



class OptDeviceInteractor(BaseOptDeviceInteractor):
    __slots__ = ()
    
    def getVehicleAfterInstall(self):
        vehicle = super(OptDeviceInteractor, self).getVehicleAfterInstall()
        vehicle.optDevices.setInstalled(*self.getItem().optDevices.layout)
        vehicle.optDevices.dynSlotType = self.getItem().optDevices.dynSlotType
        return vehicle

    
    def setItemInCurrentLayout(self, slotID, item):
        self.getCurrentLayout()[slotID] = item
        if item is not None:
            self.getItem().descriptor.installOptionalDevice(item.intCD, slotID)
        elif self.getItem().descriptor.optionalDevices[slotID] is not None:
            self.getItem().descriptor.removeOptionalDevice(slotID)

    
    def demountProcess(self, slotID, isDestroy = False, isFitting = False, everywhere = True, callback = None):
        action = ActionsFactory.getAction(ActionsFactory.REMOVE_OPT_DEVICE, self.getItem(), self.getInstalledLayout()[slotID], slotID, isDestroy, isFitting, everywhere)
        if action is not None:
            yield action.doAction()
            result = None
            callback(result)
        else:
            callback(None)

    demountProcess = adisp.adisp_process(demountProcess)
    
    def deconstructProcess(self, slotID, callback = None):
        action = ActionsFactory.getAction(ActionsFactory.DECONSTRUCT_OPT_DEVICE, self.getInstalledLayout()[slotID], self.getItem(), slotID)
        if action is not None:
            yield action.doAction()
            result = None
            callback(result)
        else:
            callback(None)

    deconstructProcess = adisp.adisp_process(deconstructProcess)
    
    def changeSlotItem(self, slotID, itemIntCD):
        if itemIntCD is not None:
            pass
        item = None
        canChange = True
        removedItem = self.getCurrentLayout()[slotID]
        if removedItem is not None:
            pass
        needToRemoveItem = removedItem in self.getInstalledLayout()
        if needToRemoveItem:
            everywhere = self.getSetupLayout().getIntCDs().count(removedItem.intCD) == 1
            yield await_callback(self.demountProcess)(self.getInstalledLayout().index(removedItem), isFitting = True, everywhere = everywhere)
            canChange = 1
        if canChange:
            self.setItemInCurrentLayout(slotID, item)
            if needToRemoveItem:
                self.onSlotAction(actionType = BaseSetupModel.DEMOUNT_SLOT_ACTION, intCD = itemIntCD, slotID = slotID)
            elif item is not None:
                self.onSlotAction(actionType = BaseSetupModel.SELECT_SLOT_ACTION, int
