# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/mechanic_logging/__init__.py
from __future__ import absolute_import
import typing
from vehicles.mechanics.mechanic_logging.mechanic_input_logger import MechanicInputLogger
from vehicles.mechanics.mechanic_logging.mechanic_interfaces import IMechanicInputLoggingComponent
if typing.TYPE_CHECKING:
    from events_containers.components.life_cycle import ILifeCycleComponent
__all__ = ('IMechanicInputLoggingComponent', 'createMechanicInputLogger')

def createMechanicInputLogger(mechanicComponent, *commands):
    return MechanicInputLogger(mechanicComponent, *commands)
