# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/battle_results/reusable/sort_keys.py
from gui.shared.gui_items import Vehicle
from gui.shared.sort_key import SortKey

class AchievementSortKey(SortKey):
    __slots__ = ('achievement', )

    def __init__(self, achievement):
        super(AchievementSortKey, self).__init__()
        self.achievement = achievement
        return

    def _cmp(self, other):
        x = self.achievement[0]
        y = other.achievement[0]
        result = cmp(y.hasRibbon(), x.hasRibbon())
        if result:
            return result
        result = cmp(y.getUserName(), x.getUserName())
        if result:
            return result
        return


class _VehicleSortKey(SortKey):
    __slots__ = ('info', )

    def __init__(self, vehicleInfo):
        super(_VehicleSortKey, self).__init__()
        self.info = vehicleInfo
        return

    def _cmp(self, other):
        left = self.info.vehicle
        right = other.info.vehicle
        if left is not None:
            level = left.level
            classOrder = self.info.getOrderByClass()
            shortName = left.shortUserName
        else:
            level = -1
            classOrder = Vehicle.UNKNOWN_VEHICLE_CLASS_ORDER
            shortName = ''
        if right is not None:
            otherLevel = right.level
            otherClassOrder = other.info.getOrderByClass()
            otherShortName = right.shortUserName
        else:
            otherLevel = -1
            otherClassOrder = Vehicle.UNKNOWN_VEHICLE_CLASS_ORDER
            otherShortName = ''
        result = cmp(otherLevel, level)
        if result:
            return result
        else:
            result = cmp(classOrder, otherClassOrder)
            if result:
                return result
            result = cmp(shortName, otherShortName)
            if result:
                return result
            return


class VehicleInfoSortKey(_VehicleSortKey):
    __slots__ = ()

    def _cmp(self, other):
        result = super(VehicleInfoSortKey, self)._cmp(other)
        if result:
            return result
        return cmp(self.info.player.realName, other.info.player.realName)


class TeamItemSortKey(_VehicleSortKey):
    __slots__ = ()

    def _cmp(self, other):
        result = super(TeamItemSortKey, self)._cmp(other)
        if result:
            return -result
        return cmp(self.info.player.realName, other.info.player.realName)


class VehicleXpSortKey(_VehicleSortKey):
    __slots__ = ()

    def _cmp(self, other):
        return cmp(other.info.xp, self.info.xp)


class RankedVehicleXpSortKey(_VehicleSortKey):
    __slots__ = ()

    def _cmp(self, other):
        return cmp(other.info.xp - other.info.xpPenalty, self.info.xp - self.info.xpPenalty)


def placeSortKey(a):
    if a.avatar is not None:
        return (a.avatar.extensionInfo.get('playerRank', 0), a.player.realName)
    else:
        return (-1, 0)
