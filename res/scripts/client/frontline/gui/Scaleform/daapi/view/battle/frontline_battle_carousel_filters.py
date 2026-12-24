# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel_filters.py
from __future__ import absolute_import
from gui.filters.carousel_filter import RoleCriteriesGroup
from gui.shared.utils.requesters.ItemsRequester import RequestCriteria, PredicateCondition
FL_RENT = RequestCriteria(PredicateCondition((lambda item: item.name.endswith('_FL'))))

class FLRentedCriteriaGroup(RoleCriteriesGroup):

    def update(self, filters):
        super(FLRentedCriteriaGroup, self).update(filters)
        if not filters['rented']:
            self._criteria |= ~FL_RENT
        return

    @staticmethod
    def isApplicableFor(vehicle):
        return True
