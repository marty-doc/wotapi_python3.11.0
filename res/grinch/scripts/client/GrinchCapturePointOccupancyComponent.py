# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/GrinchCapturePointOccupancyComponent.py
from __future__ import absolute_import
from cgf_client_common.entity_dyn_components import ReplicableDynamicScriptComponent
from grinch_common.grinch_constants import GRINCH_CAPTURABLE_POINT_COMPONENT
from shared_utils import nextTick
from vehicle_systems.stricted_loading import makeCallbackWeak

class GrinchCapturePointOccupancyComponent(ReplicableDynamicScriptComponent):

    def set_occupancyState(self, _):
        capturablePoint = self.entity.dynamicComponents.get(GRINCH_CAPTURABLE_POINT_COMPONENT)
        if capturablePoint is not None:
            nextTick(makeCallbackWeak(capturablePoint._sendEvent))()
        return
