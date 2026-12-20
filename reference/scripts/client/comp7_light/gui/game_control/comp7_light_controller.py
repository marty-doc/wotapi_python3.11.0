# Source Generated with Decompyle++
# File: comp7_light_controller.pyc (Python 2.7)

from __future__ import absolute_import
import typing
from future.utils import viewitems, viewvalues
import Event
from Event import EventManager
from comp7_light.gui.comp7_light_constants import FUNCTIONAL_FLAG
from comp7_light.helpers.comp7_light_server_settings import Comp7LightServerSettings
from comp7_light.skeletons.gui.game_control import IComp7LightProgressionController
from comp7_light_constants import Configs
from constants import COMP7_LIGHT_SCENE, ROLE_TYPE_TO_LABEL
from gui.game_control.season_provider import SeasonProvider
from gui.prb_control.entities.listener import IGlobalListener
from gui.prb_control.items import ValidationResult
from gui.prb_control.settings import PRE_QUEUE_RESTRICTION
from gui.shared.utils.requesters import REQ_CRITERIA
from gui.shared.utils.scheduled_notifications import Notifiable, TimerNotifier, SimpleNotifier
from helpers import dependency
from items import vehicles
from skeletons.gui.game_control import IComp7LightController, IHangarSpaceSwitchController
from skeletons.gui.shared import IItemsCache
if typing.TYPE_CHECKING:
    from typing import Optional
    from comp7_light.helpers.comp7_light_server_settings import _Comp7LightConfig
    from gui.shared.gui_items.Vehicle import Vehicle
    from items.vehicles import VehicleType
    from items.artefacts import Equipment

class Comp7LightController(Notifiable, SeasonProvider, IComp7LightController, IGlobalListener):
    _Comp7LightController__itemsCache = dependency.descriptor(IItemsCache)
    _Comp7LightController__progressionController = dependency.descriptor(IComp7LightProgressionController)
    _Comp7LightController__spaceSwitchController = dependency.descriptor(IHangarSpaceSwitchController)
    
    def __init__(self):
        super(Comp7LightController, self).__init__()
        self._Comp7LightController__comp7LightServerSettings = None
        self._Comp7LightController__roleEquipmentsCache = None
        self._Comp7LightController__roleOverridesCacheParameterByEquipment = { }
        self._Comp7LightController__eventsManager = EventManager()
        em = EventManager()
        self.onStatusUpdated = Event.Event(em)
        self.onStatusTick = Event.Event(em)
        self.onModeConfigChanged = Event.Event(em)

    
    def isBanned(self):
        return False

    isBanned = property(isBanned)
    
    def isOffline(self):
        return not self._Comp7LightController__itemsCache.items.stats.getCacheValue('comp7Light', { }).get('isOnline', True)

    isOffline = property(isOffline)
    
    def battleModifiers(self):
        return self.getModeSettings().battleModifiersDescr

    battleModifiers = property(battleModifiers)
    
    def init(self):
        super(Comp7LightController, self).init()
        self.addNotificator(SimpleNotifier(self.getTimer, self._Comp7LightController__timerUpdate))
        self.addNotificator(TimerNotifier(self.getTimer, self._Comp7LightController__timerTick))

    
    def fini(self):
        self.clearNotification()
        self._Comp7LightController__eventsManager.clear()
        self._Comp7LightController__clearServerSettings()
        super(Comp7LightController, self).fini()

    
    def onAccountBecomePlayer(self):
        self._Comp7LightController__initServerSettings()
        self._Comp7LightController__roleEquipmentsCache = None
        self._Comp7LightController__applyRoleEquipmentOverrides()

    
    def onAccountBecomeNonPlayer(self):
        self.stopNotification()

    
    def onAvatarBecomePlayer(self):
        if self._Comp7LightController__comp7LightServerSettings is None:
            self._Comp7LightController__initServerSettings()
        self._Comp7LightController__roleEquipmentsCache = None
        self._Comp7LightController__applyRoleEquipmentOverrides()

    
    def onConnected(self):
        self._Comp7LightController__spaceSwitchController.onCheckSceneChange += self._Comp7LightController__onCheckSceneChange

    
    def onDisconnected(self):
        self._Comp7LightController__clearServerSettings()
        self._Comp7LightController__spaceSwitchController.onCheckSceneChange -= self._Comp7LightController__onCheckSceneChange
        self.stopNotification()
        self.stopGlobalListening()
        self._Comp7LightController__roleEquipmentsCache = None

    
    def getModeSettings(self):
        if self._Comp7LightController__comp7LightServerSettings:
            return self._Comp7LightController__comp7LightServerSettings.comp7LightConfig

    
    def isEnabled(self):
        config = self.getModeSettings()
        if config is not None:
            pass
        return config.isEnabled

    
    def isFrozen(self):
        if self.getModeSettings() is not None:
            for primeTime in self.getPrimeTimes().values():
                if primeTime.hasAnyPeriods():
                    return False
            
        return True

    
    def hasActiveSeason(self, includePreannounced = False):
        if self.isAvailable():
            pass
        return bool(self.getCurrentSeason())

    
    def isAvailable(self):
        if self.isEnabled():
            pass
        return not self.isFrozen()

    
    def isBattleModifiersAvailable(self):
        return len(self.battleModifiers) > 0

    
    def isSuitableVehicle(self, vehicle):
        config = self.getModeSettings()
        if vehicle.level not in config.levels:
            restriction = PRE_QUEUE_RESTRICTION.LIMIT_LEVEL
            ctx = {
                'levels': config.levels }
        elif vehicle.compactDescr not in config.allowedVehTypes:
            restriction = PRE_QUEUE_RESTRICTION.LIMIT_VEHICLE_TYPE
            ctx = {
                'forbiddenType': vehicle.shortUserName }
        else:
            return None
        return None(False, restriction, ctx)

    
    def hasSuitableVehicles(self):
        criteria = self._Comp7LightController__filterEnabledVehiclesCriteria(~(REQ_CRITERIA.VEHICLE.EVENT_BATTLE) | ~(REQ_CRITERIA.VEHICLE.BATTLE_ROYALE) | REQ_CRITERIA.INVENTORY | ~(REQ_CRITERIA.VEHICLE.MODE_HIDDEN))
        v = self._Comp7LightController__itemsCache.items.getVehicles(criteria)
        return len(v) > 0

    
    def isModePrbActive(self):
        if self.prbEntity is None:
            return False
        return None(self.prbEntity.getModeFlags() & FUNCTIONAL_FLAG.COMP7_LIGHT)

    
    def isProgressionActive(self):
        if self._Comp7LightController__progressionController.isEnabled:
            pass
        return not (self._Comp7LightController__progressionController.isFinished)

    
    def vehicleIsAvailableForBuy(self):
        criteria = self._Comp7LightController__filterEnabledVehiclesCriteria(REQ_CRITERIA.UNLOCKED)
        criteria |= ~(REQ_CRITERIA.VEHICLE.SECRET) | ~(REQ_CRITERIA.HIDDEN)
        vUnlocked = self._Comp7LightController__itemsCache.items.getVehicles(criteria)
        return len(vUnlocked) > 0

    
    def vehicleIsAvailableForRestore(self):
        criteria = self._Comp7LightController__filterEnabledVehiclesCriteria(REQ_CRITERIA.VEHICLE.IS_RESTORE_POSSIBLE)
        vRestorePossible = self._Comp7LightController__itemsCache.items.getVehicles(criteria)
        return len(vRestorePossible) > 0

    
    def getPreannouncedSeason(self):
        pass

    
    def getRoleEquipmentKey(self, vehType):
        roleEquipmentsByVehicle = self.getModeSettings().roleEquipmentsByVehicle
        vehName = vehType.name.split(':')[-1]
        if vehName in roleEquipmentsByVehicle:
            return vehName
        return None[vehType.role]

    
    def getRoleEquipment(self, roleName):
        return self._Comp7LightController__roleEquipments.get(roleName, { }).get('item')

    
    def getEquipmentStartLevel(self, roleName):
        return self._Comp7LightController__roleEquipments.get(roleName, { }).get('startLevel')

    
    def getRoleEquipmentOverrides(self, roleName):
        return self._Comp7LightController__roleEquipments.get(roleName, { }).get('overrides', { })

    
    def getPoiEquipmentOverrides(self, poiName):
        return self.getModeSettings().poiEquipments.get(poiName, { })

    
    def getCurrentSeason(self, now = None, includePreannounced = False):
        currentSeason = super(Comp7LightController, self).getCurrentSeason(now = now)
        if not currentSeason:
            if includePreannounced:
                return self.getPreannouncedSeason()

    
    def _Comp7LightController__comp7LightCriteria(self, vehicle):
        return self.isSuitableVehicle(vehicle) is None

    
    def _Comp7LightController__timerUpdate(self):
        (status, _, _) = self.getPrimeTimeStatus()
        self.onStatusUpdated(status)

    
    def _Comp7LightController__timerTick(self):
        self.onStatusTick()

    
    def _Comp7LightController__resetTimer(self):
        self.startNotification()
        self._Comp7LightController__timerUpdate()

    
    def _Comp7LightController__updateProgressionSettings(self):
        config = self.getModeSettings()
        if config is None:
            return None
        None._Comp7LightController__progressionController.setSettings(config.progression)

    
    def _Comp7LightController__filterEnabledVehiclesCriteria(self, criteria):
        criteria = criteria | REQ_CRITERIA.CUSTOM(self._Comp7LightController__comp7LightCriteria)
        return criteria

    
    def _Comp7LightController__initServerSettings(self):
        self._Comp7LightController__comp7LightServerSettings = Comp7LightServerSettings()
        self._Comp7LightController__comp7LightServerSettings.onServerSettingsChanged += self._Comp7LightController__onServerSettingsChanged
        self._Comp7LightController__updateProgressionSettings()

    
    def _Comp7LightController__clearServerSettings(self):
        if self._Comp7LightController__comp7LightServerSettings is not None:
            self._Comp7LightController__comp7LightServerSettings.onServerSettingsChanged -= self._Comp7LightController__onServerSettingsChanged
            self._Comp7LightController__comp7LightServerSettings.fini()
        self._Comp7LightController__comp7LightServerSettings = None

    
    def _Comp7LightController__onServerSettingsChanged(self, diff):
        if Configs.COMP7_LIGHT_CONFIG.value in diff:
            self._Comp7LightController__resetTimer()
            self._Comp7LightController__updateProgressionSettings()
            self._Comp7LightController__applyRoleEquipmentOverrides()
            self.onModeConfigChanged()

    
    def _Comp7LightController__onCheckSceneChange(self):
        if not self.isModePrbActive():
            return None
        None._Comp7LightController__spaceSwitchController.hangarSpaceUpdate(COMP7_LIGHT_SCENE)

    
    def __roleEquipments(self):
        if not self._Comp7LightController__roleEquipmentsCache:
            self._Comp7LightController__roleEquipmentsCache = { }
            equipmentsCache = vehicles.g_cache.equipments()
            roleEquipmentsConfig = dict(self.getModeSettings().roleEquipments, **None)
            for (role, equipmentConfig) in viewitems(roleEquipmentsConfig):
                if equipmentConfig['equipmentID'] is not None:
                    startCharge = equipmentConfig['startCharge']
                    for levelCost in equipmentConfig['cost']:
                        if levelCost <= startCharge:
                            continue
                            startLevel = []([][levelCost])
                            self._Comp7LightController__roleEquipmentsCache[role] = {
                                'item': equipmentsCache[equipmentConfig['equipmentID']],
                                'startLevel': startLevel,
                                'overrides': equipmentConfig['overrides'] }
                            continue
                    return self._Comp7LightController__roleEquipmentsCache

    _Comp7LightController__roleEquipments = property(__roleEquipments)
    
    def _Comp7LightController__applyRoleEquipmentOverrides(self):
        equipmentsCache = vehicles.g_cache.equipments()
        roleEquipmentsConfig = self.getModeSettings().roleEquipments
        for (equipment, overrideAttr) in viewitems(self._Comp7LightController__roleOverridesCacheParameterByEquipment):
            setattr(equipment, overrideAttr, None)
        
        self._Comp7LightController__roleOverridesCacheParameterByEquipment = { }
        for equipmentConfig in viewvalues(roleEquipmentsConfig):
            for (attr, value) in viewitems(equipmentConfig['overrides']):
                equipment = equipmentsCache[equipmentConfig['equipmentID']]
                overrideAttr = attr + 'RoleOverride'
                if hasattr(equipment, overrideAttr):
                    setattr(equipment, overrideAttr, value)
                    self._Comp7LightController__roleOverridesCacheParameterByEquipment[equipment] = overrideAttr
                    continue
        



