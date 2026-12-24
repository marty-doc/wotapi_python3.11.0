# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/parts/guns/auto_shoot/__init__.py
from __future__ import absolute_import
import typing
from events_containers.common.container_wrappers import activateEventsContainer
from vehicles.parts.guns.auto_shoot.custom_integrations import AutoShootCustomIntegrations
from vehicles.parts.guns.auto_shoot.guns_interfaces import IAutoShootDispersionState, IAutoShootGunComponentState, IAutoShootGunComponent, IAutoShootingEvents, IAutoShootingListener
from vehicles.parts.guns.auto_shoot.shooting_events import AutoShootingEvents
if typing.TYPE_CHECKING:
    from Vehicle import Vehicle
__all__ = ('IAutoShootDispersionState', 'IAutoShootGunComponentState', 'IAutoShootGunComponent',
           'IAutoShootingEvents', 'IAutoShootingListener', 'createAutoShootingEvents')

@activateEventsContainer()
def createAutoShootingEvents(vehicle, component, **_):
    shootingEvents = AutoShootingEvents(component)
    AutoShootCustomIntegrations(vehicle, component).subscribeTo(shootingEvents)
    return shootingEvents
