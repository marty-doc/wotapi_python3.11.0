# Embedded file name: resource_well/scripts/client/resource_well/gui/shared/events.py
from __future__ import absolute_import
from gui.shared.events import HasCtxEvent

class ResourceWellLoadingViewEvent(HasCtxEvent):
    LOAD = 'load'
    DESTROY = 'destroy'