# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/web/web_client_api/seniority_awards/__init__.py
from __future__ import absolute_import
from helpers import dependency
from skeletons.gui.game_control import ISeniorityAwardsController
from gui.shared.event_dispatcher import showSeniorityVehicleSelectionFlow
from web.web_client_api import w2capi, w2c, W2CSchema

@w2capi(name='seniority_awards', key='action')
class SeniorityAwardsWebApi(object):
    __seniorityAwardsCtrl = dependency.descriptor(ISeniorityAwardsController)

    @w2c(W2CSchema, 'is_vehicle_selection_available')
    def isVehicleSelectionAvailable(self, _):
        return {'isVehicleSelectionAvailable': (self.__seniorityAwardsCtrl.isVehicleSelectionAvailable)}


class OpenSeniorityAwardsWebApi(object):

    @w2c(W2CSchema, 'seniority_vehicle_selection')
    def showSeniorityVehicleSelectionWindow(self, _):
        showSeniorityVehicleSelectionFlow()
        return
