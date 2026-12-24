# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/interfaces.py
from __future__ import absolute_import
import typing
from abc import abstractmethod
if typing.TYPE_CHECKING:
    from account_helpers.settings_core.settings_constants import GAME
    from aih_constants import CTRL_MODE_NAME

class IMinimapPlugin(typing.Protocol):

    @abstractmethod
    def applyNewSize(self, sizeIndex):
        raise NotImplementedError
        return

    @abstractmethod
    def updateControlMode(self, mode, vehicleID):
        raise NotImplementedError
        return

    @abstractmethod
    def initControlMode(self, mode, available):
        raise NotImplementedError
        return

    @abstractmethod
    def updateSettings(self, diff):
        raise NotImplementedError
        return

    @abstractmethod
    def setSettings(self):
        raise NotImplementedError
        return
