# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/events_containers/components/life_cycle/__init__.py
from __future__ import absolute_import
import typing
from events_containers.common.container_wrappers import activateEventsContainer
from events_containers.components.life_cycle.events import ComponentLifeCycleEvents
from events_containers.components.life_cycle.interfaces import ILifeCycleComponent, IComponentLifeCycleEvents, IComponentLifeCycleListener, IComponentLifeCycleListenerLogic
__all__ = ('ILifeCycleComponent', 'IComponentLifeCycleEvents', 'IComponentLifeCycleListener',
           'IComponentLifeCycleListenerLogic', 'ComponentLifeCycleEvents', 'isLifeCycleComponent',
           'createComponentLifeCycleEvents')

def isLifeCycleComponent(component):
    return isinstance(component, ILifeCycleComponent)


@activateEventsContainer()
def createComponentLifeCycleEvents(component, **_):
    return ComponentLifeCycleEvents(component)
