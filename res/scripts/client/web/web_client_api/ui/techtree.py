# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/web/web_client_api/ui/techtree.py
from __future__ import absolute_import
from helpers import dependency
from gui.shared import event_dispatcher
from skeletons.gui.shared import IItemsCache
from web.web_client_api import W2CSchema, w2c, Field

class _OpenTechTreeSchema(W2CSchema):
    vehicle_id = Field(required=True, type=int)


class TechTreeTabWebApiMixin(object):
    itemsCache = dependency.descriptor(IItemsCache)

    @w2c(_OpenTechTreeSchema, 'tech_tree')
    def openTechTree(self, cmd):
        event_dispatcher.showTechTree(cmd.vehicle_id)
        return

    @w2c(_OpenTechTreeSchema, 'research')
    def openResearch(self, cmd):
        event_dispatcher.showResearchView(cmd.vehicle_id)
        return

    @w2c(_OpenTechTreeSchema, 'vehicleHubOverview')
    def openVehicleHubOverview(self, cmd):
        event_dispatcher.showVehicleHubOverview(cmd.vehicle_id)
        return
