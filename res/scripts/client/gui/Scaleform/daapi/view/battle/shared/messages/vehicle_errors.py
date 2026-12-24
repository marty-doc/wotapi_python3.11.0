# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_errors.py
from __future__ import absolute_import
from debug_utils import LOG_DEBUG
from gui.Scaleform.daapi.view.battle.shared.messages import fading_messages

class VehicleErrorMessages(fading_messages.FadingMessages):

    def __init__(self):
        super(VehicleErrorMessages, self).__init__('VehicleErrorsPanel', 'vehicle_errors_panel.xml')
        return

    def __del__(self):
        LOG_DEBUG('VehicleErrorMessages panel is deleted')
        return

    def _addGameListeners(self):
        super(VehicleErrorMessages, self)._addGameListeners()
        ctrl = self.sessionProvider.shared.messages
        if ctrl is not None:
            ctrl.onShowVehicleErrorByKey += self.__onShowVehicleErrorByKey
        crosshairCtrl = self.sessionProvider.shared.crosshair
        if crosshairCtrl is not None:
            crosshairCtrl.onCrosshairViewChanged += self.__onCrosshairLayoutChanged
            crosshairCtrl.onCrosshairPositionChanged += self.__onCrosshairLayoutChanged
            crosshairCtrl.onCrosshairScaleChanged += self.__onCrosshairLayoutChanged
            self.__onCrosshairLayoutChanged()
        return

    def _removeGameListeners(self):
        ctrl = self.sessionProvider.shared.messages
        if ctrl is not None:
            ctrl.onShowVehicleErrorByKey -= self.__onShowVehicleErrorByKey
        crosshairCtrl = self.sessionProvider.shared.crosshair
        if crosshairCtrl is not None:
            crosshairCtrl.onCrosshairViewChanged -= self.__onCrosshairLayoutChanged
            crosshairCtrl.onCrosshairPositionChanged -= self.__onCrosshairLayoutChanged
            crosshairCtrl.onCrosshairScaleChanged -= self.__onCrosshairLayoutChanged
        super(VehicleErrorMessages, self)._removeGameListeners()
        return

    def __onShowVehicleErrorByKey(self, key, args=None, extra=None):
        self.showMessage(key, args, extra)
        return

    def __onCrosshairLayoutChanged(self, *_):
        crosshairCtrl = self.sessionProvider.shared.crosshair
        _, posY = crosshairCtrl.getScaledPosition()
        self.as_setCrosshairLayoutS(posY, crosshairCtrl.getViewID())
        return
