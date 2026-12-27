# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/battle_control/controllers/interfaces.py


class IBattleController(object):
    __slots__ = ()

    def startControl(self, *args):
        raise NotImplementedError
        return

    def stopControl(self):
        raise NotImplementedError
        return

    def getControllerID(self):
        raise NotImplementedError
        return


class IBattleControllersRepository(object):
    __slots__ = ()

    @classmethod
    def create(cls, setup):
        raise NotImplementedError
        return

    def destroy(self):
        raise NotImplementedError
        return

    def getController(self, ctrlID):
        raise NotImplementedError
        return

    def addController(self, ctrl):
        raise NotImplementedError
        return
