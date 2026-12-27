# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/container_views/base/context.py
from helpers import dependency
from skeletons.gui.shared import IItemsCache

class ContextBase(object):
    itemsCache = dependency.descriptor(IItemsCache)

    def __init__(self, *args, **kwargs):
        self.update(*args, **kwargs)
        return

    def update(self, *args, **kwargs):
        raise NotImplementedError
        return


class TankmanContext(ContextBase):
    __slots__ = ('_tankmanID', '_tankman', '_tankmanCurrentVehicle', '_tankmanNativeVehicle')

    def __init__(self, tankmanID, *args, **kwargs):
        self._tankmanID = None
        self._tankman = None
        super(TankmanContext, self).__init__(tankmanID)
        return

    @property
    def tankmanID(self):
        return self._tankmanID

    @property
    def tankman(self):
        return self._tankman

    def update(self, tankmanID):
        self._tankmanID = tankmanID
        self._tankman = self.itemsCache.items.getTankman(self._tankmanID)
        return
