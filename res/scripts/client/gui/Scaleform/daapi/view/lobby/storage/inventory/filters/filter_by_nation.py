# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/storage/inventory/filters/filter_by_nation.py
from __future__ import absolute_import
import nations
from gui import GUI_NATIONS
from gui.Scaleform.daapi.view.meta.ItemsWithTypeAndNationFilterTabViewMeta import ItemsWithTypeAndNationFilterTabViewMeta
from gui.impl import backport
from gui.impl.gen import R
from gui.shared.utils.requesters.ItemsRequester import REQ_CRITERIA

class FiltrableInventoryCategoryByNationTabView(ItemsWithTypeAndNationFilterTabViewMeta):

    def __init__(self):
        super(FiltrableInventoryCategoryByNationTabView, self).__init__()
        self.__selectedNationID = nations.NONE_INDEX
        return

    def selectNation(self, id):
        self.__selectedNationID = id
        self._buildItems()
        return

    def resetFilter(self):
        self.__selectedNationID = nations.NONE_INDEX
        super(FiltrableInventoryCategoryByNationTabView, self).resetFilter()
        return

    def _parseLoadedFilters(self, filterDict):
        self.__selectedNationID = filterDict['nationID']
        super(FiltrableInventoryCategoryByNationTabView, self)._parseLoadedFilters(filterDict)
        return

    def _prepareDataForFilterSaving(self):
        data = super(FiltrableInventoryCategoryByNationTabView, self)._prepareDataForFilterSaving()
        data['nationID'] = self.__selectedNationID
        return data

    def _initFilter(self):
        super(FiltrableInventoryCategoryByNationTabView, self)._initFilter()
        nationsIds = [{'id': (nations.NONE_INDEX), 'label': (backport.text(R.strings.storage.crewBooks.filters.nation.all()))}]
        for name in GUI_NATIONS:
            if name in nations.AVAILABLE_NAMES:
                nationsIds.append({'id': (nations.INDICES[name]), 'label': (backport.text(R.strings.menu.nations.dyn(name)()))})

        self.as_initNationFilterS({'enabled': True, 'selectedIndex': 0, 'data': nationsIds})
        return

    def _shouldShowCounter(self):
        return super(FiltrableInventoryCategoryByNationTabView, self)._shouldShowCounter() or self.__selectedNationID != nations.NONE_INDEX

    def _getFilteredCriteria(self):
        criteria = super(FiltrableInventoryCategoryByNationTabView, self)._getFilteredCriteria()
        if self.__selectedNationID != nations.NONE_INDEX:
            criteria |= REQ_CRITERIA.CREW_ITEM.NATIONS([self.__selectedNationID])
        return criteria
