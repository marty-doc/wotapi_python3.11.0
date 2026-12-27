# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/prb_control/storages/fun_random_storage.py
from __future__ import absolute_import
from fun_random_common.fun_constants import UNKNOWN_EVENT_ID
from gui.prb_control.storages.local_storage import SessionStorage
from helpers import dependency
from skeletons.gui.game_control import IFunRandomController

class FunRandomStorage(SessionStorage):
    __funRandomController = dependency.descriptor(IFunRandomController)

    def isModeSelected(self):
        desiredSubMode = self.__funRandomController.subModesHolder.getDesiredSubMode()
        isSelected = desiredSubMode is not None and desiredSubMode.isAvailable()
        desiredSubModeID = desiredSubMode.getSubModeID() if isSelected else UNKNOWN_EVENT_ID
        self.__funRandomController.setDesiredSubModeID(desiredSubModeID)
        return isSelected
