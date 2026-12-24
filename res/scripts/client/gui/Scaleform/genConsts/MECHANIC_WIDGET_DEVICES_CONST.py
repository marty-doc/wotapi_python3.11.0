# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/genConsts/MECHANIC_WIDGET_DEVICES_CONST.py


class MECHANIC_WIDGET_DEVICES_CONST(object):
    DEVICE_STATE_CRITICAL = 'critical'
    DEVICE_STATE_DESTROYED = 'destroyed'
    DEVICE_NONE = 'None'
    DEVICE_CHASSIS = 'chassis'
    DEVICE_ENGINE = 'engine'
    DEVICE_AMMO_BAY = 'ammoBay'
    DEVICES = [DEVICE_NONE, DEVICE_CHASSIS, DEVICE_ENGINE, DEVICE_AMMO_BAY]
    LINKAGE_DEVICE_CRITICAL = 'DeviceCriticalUI'
    LINKAGE_DEVICE_DESTROYED = 'DeviceDestroyedUI'
