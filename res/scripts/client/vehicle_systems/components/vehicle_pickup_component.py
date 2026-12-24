# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicle_systems/components/vehicle_pickup_component.py


class VehiclePickupComponent(object):
    MAX_ANGLE_DEVIATION = 5.0
    MAX_LIFETIME = 1.0

    def __init__(self, appearance):
        self.__appearance = appearance
        self.time = 0.0
        return

    @property
    def appearance(self):
        return self.__appearance
