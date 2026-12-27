# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/goodies/GoodieTargets.py
from __future__ import absolute_import
from typing import TypeVar

class GoodieTarget(object):

    def __init__(self, targetID, limit=None):
        self._targetID = targetID
        self._limit = limit
        return

    @property
    def targetID(self):
        return self._targetID

    @property
    def limit(self):
        return self._limit

    def __hash__(self):
        return hash(self._targetID)

    def __eq__(self, other):
        if isinstance(other, self.__class__):
            return self.targetID == other.targetID and self.limit == other.limit
        return False

    def __ne__(self, other):
        return not self.__eq__(other)


class GoodieTargetAvatar(GoodieTarget):
    pass


class GoodieTargetVehicle(GoodieTarget):
    pass


class HangarTarget(GoodieTarget):
    pass


class BuyPremiumAccount(HangarTarget):

    def __init__(self, targetID, limit=None):
        super(BuyPremiumAccount, self).__init__(targetID, limit)
        return


class BuySlot(HangarTarget):

    def __init__(self, targetID=None, limit=None):
        super(BuySlot, self).__init__(targetID, limit)
        return


class PostBattle(GoodieTargetVehicle):

    def __init__(self, targetID=None, limit=None):
        super(PostBattle, self).__init__(targetID, limit)
        return


class BuyGoldTankmen(HangarTarget):

    def __init__(self, targetID=None, limit=None):
        super(BuyGoldTankmen, self).__init__(targetID, limit)
        return


class BuyVehicle(HangarTarget):

    def __init__(self, targetID, limit=None):
        super(BuyVehicle, self).__init__(targetID, limit)
        return


class EpicMeta(GoodieTargetAvatar):

    def __init__(self, targetID=None, limit=None):
        super(EpicMeta, self).__init__(targetID, limit)
        return


class EpicPostBattle(PostBattle):
    pass


class DemountOptionalDevice(HangarTarget):
    pass


class DropSkill(GoodieTarget):
    pass


class XpTransfer(GoodieTarget):
    pass


class BuyPet(GoodieTarget):
    pass


GoodieTargetType = TypeVar('GoodieTargetType', bound=GoodieTarget)
