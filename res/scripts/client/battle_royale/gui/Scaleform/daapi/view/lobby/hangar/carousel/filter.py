# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar/carousel/filter.py
from __future__ import absolute_import
from account_helpers.AccountSettings import ROYALE_CAROUSEL_FILTER_1, ROYALE_CAROUSEL_FILTER_2, ROYALE_CAROUSEL_FILTER_CLIENT_1
from gui.filters import carousel_filter

class RoyaleCarouselFilter(carousel_filter.CarouselFilter):

    def __init__(self):
        super(RoyaleCarouselFilter, self).__init__()
        self._serverSections = (ROYALE_CAROUSEL_FILTER_1, ROYALE_CAROUSEL_FILTER_2)
        self._clientSections = (ROYALE_CAROUSEL_FILTER_CLIENT_1,)
        return

    def _setCriteriaGroups(self):
        self._criteriesGroups = (
         carousel_filter.EventCriteriesGroup(),
         carousel_filter.BasicCriteriesGroup())
        return

    def _getFromServerStorage(self, defaultFilters):
        return defaultFilters
