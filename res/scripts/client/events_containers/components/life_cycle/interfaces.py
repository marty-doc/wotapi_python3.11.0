# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/events_containers/components/life_cycle/interfaces.py
from __future__ import absolute_import
import typing
from events_containers.common.containers import IClientEventsContainer, IClientEventsContainerListener

class ILifeCycleComponent(object):

    @property
    def lifeCycleEvents(self):
        raise NotImplementedError
        return

    def getComponentParams(self):
        return


class IComponentLifeCycleEventsLogic(object):
    onComponentAvatarReady = None
    onComponentParamsCollected = None
    onComponentAppearanceReady = None
    onComponentAppearanceReset = None
    onComponentDestroyed = None

    def processComponentAvatarReady(self):
        raise NotImplementedError
        return

    def processAppearanceReady(self):
        raise NotImplementedError
        return

    def processAppearanceReset(self):
        raise NotImplementedError
        return

    def processParamsCollected(self):
        raise NotImplementedError
        return


class IComponentLifeCycleEvents(IClientEventsContainer, IComponentLifeCycleEventsLogic):
    pass


class IComponentLifeCycleListenerLogic(object):

    def onComponentAvatarReady(self, component):
        return

    def onComponentParamsCollected(self, params):
        return

    def onComponentAppearanceReady(self, component):
        return

    def onComponentAppearanceReset(self, component):
        return

    def onComponentDestroyed(self, component):
        return


class IComponentLifeCycleListener(IClientEventsContainerListener, IComponentLifeCycleListenerLogic):
    pass
