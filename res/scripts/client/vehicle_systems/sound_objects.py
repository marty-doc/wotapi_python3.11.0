# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicle_systems/sound_objects.py
from __future__ import absolute_import
import BigWorld
from constants import IS_EDITOR
from vehicle_systems.tankStructure import TankSoundObjectsIndexes

def getGunSoundObject(vehicle):
    if vehicle.appearance is not None and vehicle.appearance.engineAudition:
        soundObject = vehicle.appearance.engineAudition.getSoundObject(TankSoundObjectsIndexes.GUN)
        if soundObject is not None:
            return soundObject
        return SOUND_OBJECT_STUB
    return SOUND_OBJECT_STUB


def getGunSoundObjectDistance(vehicle):
    if IS_EDITOR:
        return vehicle.position.length
    return (BigWorld.camera().position - vehicle.position).length


class SoundObjectStub(object):

    def play(self, *_, **__):
        return

    def setRTPC(self, *_, **__):
        return


SOUND_OBJECT_STUB = SoundObjectStub()
