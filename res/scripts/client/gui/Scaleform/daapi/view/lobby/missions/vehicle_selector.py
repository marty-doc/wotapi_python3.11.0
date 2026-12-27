# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/missions/vehicle_selector.py
from __future__ import absolute_import
from CurrentVehicle import g_currentVehicle
from gui.filters.carousel_filter import BasicCriteriesGroup
from gui.Scaleform.daapi.settings.views import VIEW_ALIAS
from gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider import getVehicleDataVO, CarouselDataProvider, getStatusStrings
from gui.Scaleform.daapi.view.meta.MissionsVehicleSelectorMeta import MissionsVehicleSelectorMeta
from gui.Scaleform.daapi.view.meta.VehicleSelectorCarouselMeta import VehicleSelectorCarouselMeta
from gui.Scaleform.locale.QUESTS import QUESTS
from gui.Scaleform.locale.RES_ICONS import RES_ICONS
from gui.Scaleform.locale.TOOLTIPS import TOOLTIPS
from gui.prb_control.ctrl_events import g_prbCtrlEvents
from gui.shared.formatters import text_styles
from gui.shared.utils.requesters import REQ_CRITERIA

class MissionVehicleSelectorCarousel(VehicleSelectorCarouselMeta):
    _CAROUSEL_FILTERS = ('inventory', )

    def __init__(self):
        super(MissionVehicleSelectorCarousel, self).__init__()
        self._usedFilters = self._CAROUSEL_FILTERS
        self._carouselDPCls = _MissionsCarouselDataProvider
        return

    def setFilter(self, idx, selected):
        self.filter.update({(self._usedFilters[idx]): selected})
        self.applyFilter()
        return

    def getSuitableVehicles(self):
        return self._carouselDP.getSuitableVehicles()

    def getSuitableVehiclesCount(self):
        return self._carouselDP.getSuitableVehiclesCount()

    def setCriteria(self, criteria, extraConditions):
        self._carouselDP.setCriteria(criteria, extraConditions)
        self.updateVehicles()
        self._carouselDP.applyFilter(forceApply=True)
        return

    def _populate(self):
        super(MissionVehicleSelectorCarousel, self)._populate()
        self.app.loaderManager.onViewLoaded += self.__onViewLoaded
        self._setCarouselFilters()
        return

    def _dispose(self):
        self.app.loaderManager.onViewLoaded -= self.__onViewLoaded
        super(MissionVehicleSelectorCarousel, self)._dispose()
        return

    def _setCarouselFilters(self):
        raise NotImplementedError
        return

    def __onViewLoaded(self, view, *args, **kwargs):
        if view.alias == VIEW_ALIAS.VEHICLES_FILTER_POPOVER:
            view.setTankCarousel(self)
        return


class MissionVehicleSelector(MissionsVehicleSelectorMeta):

    def __init__(self):
        super(MissionVehicleSelector, self).__init__()
        self._carousel = None
        self.__isQuestForBattleRoyale = False
        return

    def setCriteria(self, criteria, extraConditions, isQuestForBattleRoyale=False):
        self.__isQuestForBattleRoyale = isQuestForBattleRoyale
        self._carousel.setCriteria(criteria, extraConditions)
        self.__updateSelectedVehicle()
        return

    def _populate(self):
        super(MissionVehicleSelector, self)._populate()
        g_currentVehicle.onChanged += self.__selectVehicle
        g_prbCtrlEvents.onVehicleClientStateChanged += self.__onVehicleClientStateChanged
        self._carousel = self.components.get(self._getCarouselAlias())
        self.__updateSelectedVehicle()
        return

    def _dispose(self):
        g_currentVehicle.onChanged -= self.__selectVehicle
        g_prbCtrlEvents.onVehicleClientStateChanged -= self.__onVehicleClientStateChanged
        self._carousel = None
        super(MissionVehicleSelector, self)._dispose()
        return

    @classmethod
    def _getCarouselAlias(cls):
        raise NotImplementedError
        return

    def __selectVehicle(self):
        self.__updateSelectedVehicle()
        self.as_closeS()
        return

    def __onVehicleClientStateChanged(self, vehicles):
        self.__selectVehicle()
        return

    def __updateSelectedVehicle(self):
        vehicle = g_currentVehicle.item
        suitableVehicles = self._carousel.getSuitableVehicles()
        if self.__isQuestForBattleRoyale:
            selectedVeh = None
            status = ''
            title = ''
        else:
            if suitableVehicles and vehicle and vehicle.intCD in suitableVehicles:
                selectedVeh = getVehicleDataVO(vehicle)
                status = text_styles.bonusAppliedText(QUESTS.MISSIONS_VEHICLESELECTOR_STATUS_SELECTED)
            elif suitableVehicles:
                label = QUESTS.MISSIONS_VEHICLESELECTOR_STATUS_SELECT
                style = text_styles.premiumVehicleName
                selectedVeh = {'buyTank': True, 
                   'iconSmall': (RES_ICONS.MAPS_ICONS_LIBRARY_EMPTY_SELECTION), 
                   'smallInfoText': (style(label)), 
                   'tooltip': (TOOLTIPS.MISSIONS_VEHICLE_SELECTOR_SELECT)}
                status = ''
            else:
                label = QUESTS.MISSIONS_VEHICLESELECTOR_STATUS_LIST
                style = text_styles.premiumVehicleName
                selectedVeh = {'buyTank': True, 
                   'iconSmall': (RES_ICONS.MAPS_ICONS_LIBRARY_EMPTY_SELECTION), 
                   'smallInfoText': (style(label)), 
                   'tooltip': (TOOLTIPS.MISSIONS_VEHICLE_SELECTOR_LIST)}
                status = self._getNotAvailableStatusText()
            selectedVeh.update(isUseRightBtn=False)
            selectedVeh.update(clickEnabled=True)
            title = self._getTitle()
        self.as_setInitDataS({'title': title, 
           'statusText': status})
        self.as_showSelectedVehicleS(selectedVeh)
        return

    def _getTitle(self):
        return ''

    def _getNotAvailableStatusText(self):
        return ''


class _MissionsCarouselDataProvider(CarouselDataProvider):

    def __init__(self, carouselFilter, itemsCache):
        super(_MissionsCarouselDataProvider, self).__init__(carouselFilter, itemsCache)
        self.__suitableVehiclesIDs = []
        self.__extraConditions = []
        return

    def setCriteria(self, criteria, extraConditions):
        self._baseCriteria = criteria
        self.__extraConditions = extraConditions
        self._filter.reset(exceptions=('inventory', ))
        return

    def getSuitableVehicles(self):
        return self.__suitableVehiclesIDs

    def getSuitableVehiclesCount(self):
        return len(self.__suitableVehiclesIDs)

    def _dispose(self):
        self.__extraConditions = []
        super(_MissionsCarouselDataProvider, self)._dispose()
        return

    def _addCriteria(self):
        self._addVehicleItemsByCriteria(self._baseCriteria)
        return

    def _buildVehicleItems(self):
        self.__suitableVehiclesIDs = []
        super(_MissionsCarouselDataProvider, self)._buildVehicleItems()
        return

    def _buildVehicle(self, vehicle):
        vehicleVO = super(_MissionsCarouselDataProvider, self)._buildVehicle(vehicle)
        vehicleVO.update(isUseRightBtn=False)
        xpFactor = self._itemsCache.items.shop.dailyXPFactor
        if vehicle.isInInventory and vehicle.activeInNationGroup:
            for condition in self.__extraConditions:
                isOk, reason = condition.isAvailableReason(vehicle)
                if not isOk:
                    smallStatus, largeStatus = getStatusStrings(reason, ctx={'factor': xpFactor})
                    vehicleVO.update(smallInfoText=smallStatus, infoText=largeStatus, lockBackground=True, clickEnabled=False, infoImgSrc='', isCritInfo=False)
                    break
            else:
                self.__suitableVehiclesIDs.append(vehicle.intCD)

        return vehicleVO


class SelectorCriteriesGroup(BasicCriteriesGroup):

    def update(self, filters):
        super(SelectorCriteriesGroup, self).update(filters)
        if filters['inventory']:
            self._criteria |= REQ_CRITERIA.INVENTORY | REQ_CRITERIA.VEHICLE.ACTIVE_IN_NATION_GROUP
        return
