# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/gui/turret_gun_angles.py


class ITurretAndGunAngles(object):

    def init(self):
        raise NotImplementedError
        return

    def destroy(self):
        raise NotImplementedError
        return

    def reset(self):
        raise NotImplementedError
        return

    def set(self, gunPitch=0.0, turretYaw=0.0):
        raise NotImplementedError
        return

    def getGunPitch(self):
        raise NotImplementedError
        return

    def getTurretYaw(self):
        raise NotImplementedError
        return
