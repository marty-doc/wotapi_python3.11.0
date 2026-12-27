# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/currency_reserves/notifications/free_xp_vehicle_obtained_notification.py
from __future__ import absolute_import
from gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model import FreeXpVehicleObtainedModel
from gui.impl.lobby.gf_notifications import NotificationBase

class FreeXPVehicleObtainedNotification(NotificationBase):

    def __init__(self, resId, *args, **kwargs):
        super(FreeXPVehicleObtainedNotification, self).__init__(resId, FreeXpVehicleObtainedModel(), *args, **kwargs)
        return

    @property
    def viewModel(self):
        return self.getViewModel()

    def _getEvents(self):
        events = super(FreeXPVehicleObtainedNotification, self)._getEvents()
        return events + (
         (
          self.viewModel.onClick, self.__onClick),)

    def _update(self):
        with self.viewModel as tx:
            tx.setIsPopUp(self._isPopUp)
        return

    def __onClick(self):
        from gui.shared.event_dispatcher import showPiggyBankView
        showPiggyBankView()
        self._closeNotificationCenter()
        return
