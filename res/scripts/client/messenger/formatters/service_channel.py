# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/messenger/formatters/service_channel.py
from __future__ import absolute_import, unicode_literals
import logging, operator, time, typing
from collections import OrderedDict, defaultdict, deque
from copy import copy, deepcopy
from itertools import islice
from future.moves.queue import Queue
from future.utils import iteritems, itervalues, viewitems, viewvalues
from past.builtins import basestring
import BigWorld, ArenaType, constants, nations, personal_missions
from adisp import adisp_async, adisp_process
from shared_utils import BoundMethodWeakref, first
from achievements20.cache import ALLOWED_ACHIEVEMENT_TYPES
from arena_bonus_type_caps import ARENA_BONUS_TYPE_CAPS as BONUS_CAPS
from battle_pass_common import BATTLE_PASS_CHOICE_REWARD_OFFER_GIFT_TOKENS, BATTLE_PASS_TOKEN_3D_STYLE, NON_CHAPTER_ID, BattlePassRewardReason, CurrencyBP, FinalReward, isPostProgressionChapter
from battle_royale.skeletons.game_controller import IBRProgressionOnTokensController
from blueprints.BlueprintTypes import BlueprintTypes
from blueprints.FragmentTypes import getFragmentType
from cache import cached_property
from chat_shared import SYS_MESSAGE_TYPE, MapRemovalReason, decompressSysMessage
from constants import ARENA_GUI_TYPE, AUTO_MAINTENANCE_RESULT, AUTO_MAINTENANCE_TYPE, FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA, FINISH_REASON, INVOICE_ASSET, KICK_REASON, KICK_REASON_NAMES, NC_MESSAGE_PRIORITY, NC_MESSAGE_TYPE, OFFER_TOKEN_PREFIX, PREBATTLE_TYPE, PREMIUM_ENTITLEMENTS, PREMIUM_TYPE, RESTRICTION_TYPE, SCENARIO_RESULT, SYS_MESSAGE_CLAN_EVENT, SYS_MESSAGE_CLAN_EVENT_NAMES, SYS_MESSAGE_FORT_EVENT_NAMES, SwitchState
from debug_utils import LOG_DEBUG_DEV, LOG_ERROR
from dog_tags_common.components_config import componentConfigAdapter
from dog_tags_common.config.common import ComponentPurpose, ComponentViewType
from dossiers2.custom.records import DB_ID_TO_RECORD
from dossiers2.custom.collector20 import COLLECTOR20_BADGE_IDS, COLLECTOR20_MEDAL_ID
from dossiers2.ui.achievements import ACHIEVEMENT_BLOCK, BADGES_BLOCK
from dossiers2.ui.layouts import IGNORED_BY_BATTLE_RESULTS
from epic_constants import EPIC_BATTLE_LEVEL_IMAGE_INDEX
from exchange.personal_discounts_constants import EXCHANGE_RATE_FREE_XP_NAME, EXCHANGE_RATE_GOLD_NAME
from exchange.personal_discounts_parser import convertTokensToExchangeDiscounts
from fairplay_violation_types import FAIRPLAY_EXCLUDED_ARENA_BONUS_TYPES, getFairplayViolationLocale, getPenaltyTypeAndViolationName
from goodies.goodie_constants import GOODIE_VARIETY
from gui import GUI_NATIONS, GUI_SETTINGS
from gui.Scaleform.genConsts.CURRENCIES_CONSTANTS import CURRENCIES_CONSTANTS
from gui.Scaleform.genConsts.RANKEDBATTLES_ALIASES import RANKEDBATTLES_ALIASES
from gui.SystemMessages import SM_TYPE
from gui.achievements.achievements_constants import Achievements20SystemMessages
from gui.clans.formatters import getClanFullName
from gui.collection.collections_constants import COLLECTION_ITEM_PREFIX_NAME
from gui.dog_tag_composer import dogTagComposer
from gui.game_control.blueprints_convert_sale_controller import BCSActionState
from gui.impl import backport
from gui.impl.backport import getNiceNumberFormat, getShortDateTimeFormat
from gui.impl.gen import R
from gui.impl.lobby.winback.winback_helpers import getDiscountFromBlueprint, getDiscountFromGoody, getLevelFromSelectableToken
from gui.impl.lobby.currency_reserves.helpers import getDeltaTimeHelper
from gui.mapbox.mapbox_helpers import formatMapboxRewards
from gui.prb_control.formatters import getPrebattleFullDescription
from gui.prestige.prestige_helpers import getCurrentGrade, hasVehiclePrestige, mapGradeIDToUI, needShowPrestigeMilestonesRewardWindow, needShowPrestigeRewardWindow, prestigePointsToXP
from gui.ranked_battles.constants import YEAR_AWARD_SELECTABLE_OPT_DEVICE_PREFIX, YEAR_POINTS_TOKEN
from gui.ranked_battles.ranked_helpers import getBonusBattlesIncome, getQualificationBattlesCountFromID, isQualificationQuestID
from gui.ranked_battles.ranked_models import PostBattleRankInfo, RankChangeStates
from gui.server_events.finders import PERSONAL_MISSION_TOKEN, isPMPoints
from gui.server_events.awards_formatters import BATTLE_BONUS_X5_TOKEN, CREW_BONUS_X3_TOKEN, CompletionTokensBonusFormatter
from gui.server_events.bonuses import EntitlementBonus, MetaBonus, SelectableBonus, getMergedBonusesFromDicts
from gui.server_events.recruit_helper import getRecruitInfo
from gui.shared import formatters as shared_fmts
from gui.shared.formatters import icons, text_styles
from gui.shared.formatters.currency import applyAll, getBWFormatter, getStyle
from gui.shared.formatters.time_formatters import RentDurationKeys, getTillTimeByResource, getTimeLeftInfo
from gui.shared.gui_items import GUI_ITEM_TYPE, getItemTypeID
from gui.shared.gui_items.Tankman import BaseBookConvertingFormatter, Tankman
from gui.shared.gui_items.Vehicle import getShortUserName, getUserName, getWotPlusExclusiveVehicleTypeUserName
from gui.shared.gui_items.crew_skin import localizedFullName
from gui.shared.gui_items.dossier.achievements.abstract.class_progress import ClassProgressAchievement
from gui.shared.gui_items.dossier.factories import getAchievementFactory
from gui.shared.gui_items.fitting_item import RentalInfoProvider
from gui.shared.money import MONEY_UNDEFINED, ZERO_MONEY, Currency, Money
from gui.shared.notifications import NotificationGroup, NotificationGuiSettings, NotificationPriorityLevel
from gui.shared.system_factory import collectLootBoxAutoOpenSubFormatters, collectModeNameKwargsByBonusType, collectTokenQuestsSubFormatters
from gui.shared.utils.requesters.ShopRequester import _NamedGoodieData
from gui.shared.utils.requesters.blueprints_requester import getFragmentNationID, getUniqueBlueprints
from gui.shared.utils.transport import z_loads
from helpers import dependency, getLocalizedData, html, i18n, int2roman, time_utils
from items import ITEM_TYPE_NAMES
from items import ITEM_TYPES as I_T
from items import getTypeInfoByIndex, getTypeInfoByName, tankmen
from items import vehicles as vehicles_core
from items.components.c11n_constants import UNBOUND_VEH_KEY, CustomizationType, CustomizationTypeNames
from items.components.crew_books_constants import CREW_BOOK_RARITY
from items.components.crew_skins_constants import NO_CREW_SKIN_ID
from items.tankmen import RECRUIT_TMAN_TOKEN_PREFIX
from items.vehicles import getVehicleType
from maps_training_common.maps_training_constants import SCENARIO_INDEXES
from messenger import g_settings
from messenger.ext import passCensor
from messenger.formatters import NCContextItemFormatter, TimeFormatter
from messenger.formatters.service_channel_helpers import EOL, MessageData, extractLockedStyle, getCustomizationItem, getCustomizationItemData, getRewardsForQuests, mergeRewards, parseTokenBonusCount, popCollectionEntitlements
from messenger.proto.bw.wrappers import ServiceChannelMessage
from nations import NAMES
from piggy_bank_common.settings_constants import CREDITS_VALUE_KEY, FREE_XP_VALUE_KEY, GOLD_VALUE_KEY
from skeletons.gui.battle_matters import IBattleMattersController
from skeletons.gui.customization import ICustomizationService
from helpers.rest_bonus import getRestBonusData
from skeletons.gui.game_control import IBattlePassController, IBattleRoyaleController, ICollectionsSystemController, IEpicBattleMetaGameController, IFunRandomController, ILootBoxSystemController, IMapboxController, IRankedBattlesController, IRestBonusController, IWinbackController
from skeletons.gui.goodies import IGoodiesCache
from skeletons.gui.lobby_context import ILobbyContext
from skeletons.gui.offers import IOffersDataProvider
from skeletons.gui.platform.catalog_service_controller import IPurchaseCache
from skeletons.gui.server_events import IEventsCache
from skeletons.gui.shared import IItemsCache
if typing.TYPE_CHECKING:
    from typing import Any, Dict, List, Tuple, Callable, Optional, Union
    from account_helpers.offers.events_data import OfferEventData, OfferGift
    from gui.platform.catalog_service.controller import _PurchaseDescriptor
    from gui.goodies.goodie_items import Booster
_logger = logging.getLogger(__name__)
_TEMPLATE = bu'template'
_RENT_TYPE_NAMES = {(RentDurationKeys.DAYS): bu'rentDays', 
   (RentDurationKeys.BATTLES): bu'rentBattles', 
   (RentDurationKeys.WINS): bu'rentWins'}
_PREMIUM_MESSAGES = {(PREMIUM_TYPE.BASIC): {(str(SYS_MESSAGE_TYPE.premiumBought)): (R.strings.messenger.serviceChannelMessages.premiumBought()), 
                          (str(SYS_MESSAGE_TYPE.premiumExtended)): (R.strings.messenger.serviceChannelMessages.premiumExtended()), 
                          (str(SYS_MESSAGE_TYPE.premiumExpired)): (R.strings.messenger.serviceChannelMessages.premiumExpired()), 
                          (str(SYS_MESSAGE_TYPE.premiumChanged)): (R.strings.messenger.serviceChannelMessages.premiumChanged())}, 
   (PREMIUM_TYPE.PLUS): {(str(SYS_MESSAGE_TYPE.premiumBought)): (R.strings.messenger.serviceChannelMessages.premiumPlusBought()), 
                         (str(SYS_MESSAGE_TYPE.premiumExtended)): (R.strings.messenger.serviceChannelMessages.premiumPlusExtended()), 
                         (str(SYS_MESSAGE_TYPE.premiumExpired)): (R.strings.messenger.serviceChannelMessages.premiumPlusExpired()), 
                         (str(SYS_MESSAGE_TYPE.premiumChanged)): (R.strings.messenger.serviceChannelMessages.premiumPlusChanged())}}
_PREMIUM_TEMPLATES = {(PREMIUM_ENTITLEMENTS.BASIC): bu'battleQuestsPremium', 
   (PREMIUM_ENTITLEMENTS.PLUS): bu'battleQuestsPremiumPlus'}
EPIC_LEVELUP_TOKEN_TEMPLATE = bu'epicmetagame:levelup:'

def _getTimeStamp(message):
    if message.createdAt is not None:
        result = time_utils.getTimestampFromUTC(message.createdAt.timetuple())
    else:
        result = time_utils.getCurrentTimestamp()
    return result


def _extendCustomizationData(newData, extendable, htmlTplPostfix):
    if extendable is None:
        return
    else:
        customizations = newData.get(bu'customizations', [])
        for customizationItem in customizations:
            splittedCustType = customizationItem.get(bu'custType', bu'').split(bu':')
            custType = splittedCustType[0]
            custValue = customizationItem[bu'value']
            if custValue > 0:
                operation = bu'added'
            elif custValue < 0:
                operation = bu'removed'
            else:
                operation = None
            if operation is not None:
                guiItemType, itemUserName = getCustomizationItemData(customizationItem[bu'id'], custType)
                custValue = abs(custValue)
                if custValue > 1:
                    extendable.append(backport.text(R.strings.system_messages.customization.dyn(operation).dyn((bu'{}Value').format(guiItemType))(), itemUserName, custValue))
                else:
                    extendable.append(backport.text(R.strings.system_messages.customization.dyn(operation).dyn(guiItemType)(), itemUserName))
            if bu'compensatedNumber' in customizationItem:
                compStr = InvoiceReceivedFormatter.getCustomizationCompensationString(customizationItem, htmlTplPostfix=htmlTplPostfix)
                if compStr:
                    extendable.append(compStr)

        return


@dependency.replace_none_kwargs(lobbyContext=ILobbyContext, itemsCache=IItemsCache)
def _extendCrewSkinsData(newData, extendable, lobbyContext=None, itemsCache=None):
    if extendable is None:
        return
    else:
        crewSkinsData = newData.get(bu'crewSkins', None)
        if crewSkinsData is None:
            return
        totalCompensation = ZERO_MONEY
        accrued = []
        debited = []
        for crewSkinData in crewSkinsData:
            crewSkinID = crewSkinData.get(bu'id', NO_CREW_SKIN_ID)
            count = crewSkinData.get(bu'count', 0)
            if crewSkinID != NO_CREW_SKIN_ID:
                totalCompensation += Money(credits=crewSkinData.get(bu'customCompensation', 0))
                if count:
                    crewSkinItem = itemsCache.items.getCrewSkin(crewSkinID)
                    if crewSkinItem is not None:
                        crewSkinUserStrings = accrued if count > 0 else debited
                        if abs(count) > 1:
                            crewSkinUserStrings.append(backport.text(R.strings.messenger.serviceChannelMessages.crewSkinsCount(), label=localizedFullName(crewSkinItem), count=str(abs(count))))
                        else:
                            crewSkinUserStrings.append(localizedFullName(crewSkinItem))

        if accrued:
            resultStr = g_settings.htmlTemplates.format(bu'crewSkinsAccruedReceived', ctx={bu'crewSkins': ((bu', ').join(accrued))})
            extendable.append(resultStr)
        if debited:
            resultStr = g_settings.htmlTemplates.format(bu'crewSkinsDebitedReceived', ctx={bu'crewSkins': ((bu', ').join(debited))})
            extendable.append(resultStr)
        formattedCurrencies = []
        currencies = totalCompensation.getSetCurrencies(byWeight=True)
        for currency in currencies:
            formattedCurrencies.append(applyAll(currency, totalCompensation.get(currency=currency)))

        if formattedCurrencies:
            extendable.append(backport.text(R.strings.system_messages.crewSkinsCompensation.success(), compensation=(bu', ').join(formattedCurrencies)))
        return


def _processRareAchievements(rares):
    unknownAchieves = 0
    achievements = []
    for rareID in rares:
        achieve = getAchievementFactory((ACHIEVEMENT_BLOCK.RARE, rareID)).create()
        if achieve is None:
            unknownAchieves += 1
        else:
            achievements.append(achieve.getUserName())

    if unknownAchieves:
        shortcut = R.strings.system_messages.actionAchievement
        if unknownAchieves > 1:
            shortcut = R.strings.system_messages.actionAchievements
        achievements.append(backport.text(shortcut.title()))
    return achievements


def _getRareAchievements(dossiers):
    rares = []
    for d in itervalues(dossiers):
        it = d if not isinstance(d, dict) else iteritems(d)
        for (blck, _), rec in it:
            if blck == ACHIEVEMENT_BLOCK.RARE:
                rares.append(rec[bu'value'])

    return rares


def _toPairLists(dct):
    return [[k, v] for k, v in iteritems(dct)]


def _composeAchievements(dossiers):
    result = {}
    for dossierKey, rec in iteritems(dossiers):
        uniqueReceived, uniqueRemoved, other = {}, {}, []
        it = rec if not isinstance(rec, dict) else iteritems(rec)
        for recType, recData in it:
            value = recData[bu'value']
            if value == 0:
                continue
            updated = uniqueReceived if value > 0 else uniqueRemoved
            _updateUnique(recType, recData, updated, other)

        result[dossierKey] = _toPairLists(uniqueReceived) + _toPairLists(uniqueRemoved) + other

    return result


def _updateUnique(recType, recData, uniqueAchieves, nonMerged):
    if recType not in uniqueAchieves:
        uniqueAchieves[recType] = recData
        return
    savedRecData = uniqueAchieves[recType]
    if savedRecData[bu'type'] == recData[bu'type']:
        savedRecData[bu'value'] += recData[bu'value']
        savedActualValue = savedRecData[bu'actualValue']
        updateFunc = max if recData[bu'value'] > 0 else min
        savedRecData[bu'actualValue'] = updateFunc(savedActualValue, recData[bu'actualValue'])
    else:
        nonMerged.append([recType, recData])
    return


def _getFormatAchieveString(name, block, recData):
    if bu'actualValue' in recData:
        achieve = getAchievementFactory((block, name)).create(recData[bu'actualValue'])
    else:
        achieve = None
        _logger.warning(bu'Couldn't find 'actualValue' field in data %s', recData)
    if achieve is not None:
        achieveName = achieve.getUserName()
    else:
        achieveName = backport.text(R.strings.achievements.dyn(name)())
    if not isinstance(achieve, ClassProgressAchievement):
        value = abs(recData[bu'value'])
        if value > 1:
            return (bu'').join((achieveName,
             backport.text(R.strings.messenger.serviceChannelMessages.multiplier(), count=backport.getIntegralFormat(value))))
    return achieveName


def _getRaresAchievementsStrings(battleResults):
    dossiers = battleResults.get(bu'dossier', {})
    rares = []
    for d in itervalues(dossiers):
        it = d if not isinstance(d, dict) else iteritems(d)
        for (blck, _), rec in it:
            if blck == ACHIEVEMENT_BLOCK.RARE:
                value = rec[bu'value']
                if value > 0:
                    rares.append(value)

    if rares:
        return _processRareAchievements(rares)
    else:
        return


def _getCrewBookUserString(itemDescr):
    params = {}
    if itemDescr.type not in CREW_BOOK_RARITY.NO_NATION_TYPES:
        params[bu'nation'] = i18n.makeString((bu'#nations:{}').format(itemDescr.nation))
    return i18n.makeString(itemDescr.name, **params)


def _getAchievementsFromQuestData(data):
    achievesList = []
    for rec in data.get(bu'dossier', {}).values():
        it = rec if not isinstance(rec, dict) else iteritems(rec)
        for (block, name), value in it:
            if block not in ACHIEVEMENT_BLOCK.ALL:
                continue
            achieve = getAchievementFactory((block, name)).create(value.get(bu'actualValue', 0))
            if achieve is not None:
                achievesList.append(achieve.getUserName())
            else:
                achievesList.append(backport.text(R.strings.achievements.dyn(name)()))

    return achievesList


def _processTankmanToken(tokenName):
    if tokenName.startswith(RECRUIT_TMAN_TOKEN_PREFIX):
        tankmanInfo = getRecruitInfo(tokenName)
        if tankmanInfo is not None:
            rBattlePass = R.strings.battle_pass
            text = backport.text(rBattlePass.universalTankmanBonus(), name=tankmanInfo.getFullUserName())
            return g_settings.htmlTemplates.format(bu'battlePassTMan', {bu'text': text})
    return


def _processOfferToken(tokenName, count):
    if tokenName.startswith(OFFER_TOKEN_PREFIX):
        text = backport.text(R.strings.messenger.serviceChannelMessages.offerTokenBonus.title())
        offerName = g_settings.htmlTemplates.format(bu'offerTokenText', {bu'text': text})
        template = bu'offersAccruedInvoiceReceived' if count > 0 else bu'offersDebitedInvoiceReceived'
        return g_settings.htmlTemplates.format(template, {bu'offer': offerName})
    else:
        return


def _processPersonalExchangeRateToken(data, itemsCache):
    discountsList = []
    for tokenName, tokenData in iteritems(data):
        discount, infoStr = (None, u'')
        tokenInfo = (tokenData.get(bu'expires', {}).get(bu'at', 0), tokenData.get(bu'count', 0))
        if tokenName.startswith(EXCHANGE_RATE_FREE_XP_NAME):
            discount = convertTokensToExchangeDiscounts({tokenName: tokenInfo}, itemsCache.items.shop.defaults.freeXPConversion, time_utils.getServerUTCTime())
            infoStr = R.strings.personal_exchange_rates.xpExchangeDiscount.invoice.rate()
        if tokenName.startswith(EXCHANGE_RATE_GOLD_NAME):
            discount = convertTokensToExchangeDiscounts({tokenName: tokenInfo}, itemsCache.items.shop.defaults.exchangeRate, time_utils.getServerUTCTime())
            infoStr = R.strings.personal_exchange_rates.goldExchangeDiscount.invoice.rate()
        if discount is not None:
            discount = discount[0]
            discountsList.append(backport.text(infoStr, goldRate=discount.goldRateValue, resourceRate=discount.resourceRateValue))

    return discountsList


@dependency.replace_none_kwargs(collections=ICollectionsSystemController)
def _getCollectionItemName(entitlementName, collections=None):
    from gui.collection.collections_helpers import getItemName
    collectionID, itemID = entitlementName.split(bu'_')[2:]
    return getItemName(int(collectionID), collections.getCollectionItem(int(collectionID), int(itemID)))


class ServiceChannelFormatter(object):

    def format(self, data, *args):
        return []

    def isNotify(self):
        return True

    def isAsync(self):
        return False

    def canBeEmpty(self):
        return False

    def _getGuiSettings(self, data, key=None, priorityLevel=None, messageType=None, messageSubtype=None, decorator=None):
        try:
            isAlert = data.isHighImportance and data.active
        except AttributeError:
            isAlert = False

        if priorityLevel is None:
            priorityLevel = g_settings.msgTemplates.priority(key)
        lifeTime = g_settings.msgTemplates.lifeTime(key)
        groupID = g_settings.msgTemplates.groupID(key) or NotificationGroup.INFO
        return NotificationGuiSettings(self.isNotify(), priorityLevel, isAlert, messageType=messageType, messageSubtype=messageSubtype, decorator=decorator, groupID=groupID, lifeTime=lifeTime)


class SimpleFormatter(ServiceChannelFormatter):

    def __init__(self, templateName):
        self._template = templateName
        return

    def format(self, message, *args):
        if message is None:
            return []
        else:
            formatted = g_settings.msgTemplates.format(self._template, ctx=self.getCtx(message, *args))
            messageType = message.type if isinstance(message, ServiceChannelMessage) else None
            return [MessageData(formatted, self._getGuiSettings(message, self._template, messageType=messageType))]

    def getCtx(self, message, *args):
        return


class GeneralFormatter(SimpleFormatter):

    def getCtx(self, message, *args):
        ctx = {}
        title = self.getTitle(message, *args)
        text = self.getText(message, *args)
        values = self.getValues(message, *args) or {}
        if title:
            ctx[bu'title'] = title
        if text:
            ctx[bu'text'] = text
        ctx.update(values)
        return ctx

    def getTitle(self, message, *args):
        return

    def getText(self, message, *args):
        return

    def getValues(self, message, *args):
        return


class ExclusiveVehicleWotPlusFormatter(ServiceChannelFormatter):

    def __init__(self, isEnabled=False):
        self.template = bu'WotPlusExclusiveVehicleDisabledMessage' if not isEnabled else bu'WotPlusExclusiveVehicleEnabledMessage'
        return

    def format(self, message, *args):
        if message.data:
            formatted = g_settings.msgTemplates.format(self.template, ctx={bu'vehicleName': (self.__getVehicleName(message.data.get(bu'vehCD', -1))), 
               bu'vehicleType': (self.__getVehicleType(message.data.get(bu'vehCD', -1)))})
            return [
             MessageData(formatted, self._getGuiSettings(message, self.template))]
        return []

    def __getVehicleName(self, vehTypeCD):
        return getUserName(getVehicleType(vehTypeCD))

    def __getVehicleType(self, vehTypeCD):
        return getWotPlusExclusiveVehicleTypeUserName(getVehicleType(vehTypeCD).getVehicleClass())


class WaitItemsSyncFormatter(ServiceChannelFormatter):
    _itemsCache = dependency.descriptor(IItemsCache)

    def __init__(self):
        self.__callbackQueue = None
        return

    def isAsync(self):
        return True

    @adisp_async
    def _waitForSyncItems(self, callback):
        if self._itemsCache.isSynced():
            callback(True)
        else:
            self.__registerHandler(callback)
        return

    def __registerHandler(self, callback):
        if not self.__callbackQueue:
            self.__callbackQueue = Queue()
        self.__callbackQueue.put(callback)
        self._itemsCache.onSyncCompleted += self.__onSyncCompleted
        return

    def __unregisterHandler(self):
        self.__callbackQueue = None
        self._itemsCache.onSyncCompleted -= self.__onSyncCompleted
        return

    def __onSyncCompleted(self, *_):
        while not self.__callbackQueue.empty():
            try:
                self.__callbackQueue.get_nowait()(self._itemsCache.isSynced())
            except Exception:
                _logger.exception(bu'Exception in service channel formatter')

        self.__unregisterHandler()
        return


class ServerRebootFormatter(ServiceChannelFormatter):

    def format(self, message, *args):
        if message.data:
            local_dt = time_utils.utcToLocalDatetime(message.data)
            formatted = g_settings.msgTemplates.format(bu'serverReboot', ctx={bu'date': (local_dt.strftime(bu'%c'))})
            return [
             MessageData(formatted, self._getGuiSettings(message, bu'serverReboot'))]
        else:
            return [
             MessageData(None, None)]


class ServerRebootCancelledFormatter(ServiceChannelFormatter):

    def format(self, message, *args):
        if message.data:
            local_dt = time_utils.utcToLocalDatetime(message.data)
            formatted = g_settings.msgTemplates.format(bu'serverRebootCancelled', ctx={bu'date': (local_dt.strftime(bu'%c'))})
            return [
             MessageData(formatted, self._getGuiSettings(message, bu'serverRebootCancelled'))]
        else:
            return [
             MessageData(None, None)]


class FormatSpecialReward(object):
    __lobbyContext = dependency.descriptor(ILobbyContext)
    __battleMattersController = dependency.descriptor(IBattleMattersController)
    __winbackController = dependency.descriptor(IWinbackController)
    __funRandomController = dependency.descriptor(IFunRandomController)

    def getString(self, message):
        formattedItems = self.__formattedItems(message)
        if not formattedItems:
            return None
        else:
            return g_settings.msgTemplates.format(bu'specialReward', ctx={bu'specialRewardItems': formattedItems})

    def __formattedItems(self, message):
        data = message.data
        itemsNames = []
        data = self.__extractExcludedItems(data)
        itemsNames.extend(self.__getCrewBookNames(data.get(bu'items', {})))
        itemsNames.extend(self.__getBlueprintNames(data.get(bu'blueprints', {})))
        if not itemsNames:
            return None
        else:
            return g_settings.htmlTemplates.format(bu'specialRewardItems', ctx={bu'names': ((bu'<br/>').join(itemsNames))})

    def __getCrewBookNames(self, items):
        result = []
        for intCD, count in iteritems(items):
            itemTypeID, _, _ = vehicles_core.parseIntCompactDescr(intCD)
            if itemTypeID != I_T.crewBook:
                continue
            itemDescr = tankmen.getItemByCompactDescr(intCD)
            name = _getCrewBookUserString(itemDescr)
            result.append(backport.text(R.strings.messenger.serviceChannelMessages.battleResults.quests.c_items.name(), name=name, count=backport.getIntegralFormat(count)))

        return result

    def __getBlueprintNames(self, blueprints):
        vehicleFragments, nationFragments, universalFragments = getUniqueBlueprints(blueprints)
        result = []
        for fragmentCD, count in iteritems(vehicleFragments):
            fragmentsCount = backport.getIntegralFormat(count)
            vehicleName = getUserName(vehicles_core.getVehicleType(abs(fragmentCD)))
            result.append(backport.text(R.strings.messenger.serviceChannelMessages.specialReward.vehicleBlueprints(), vehicleName=vehicleName, fragmentsCount=fragmentsCount))

        for nationID, count in iteritems(nationFragments):
            fragmentsCount = backport.getIntegralFormat(count)
            nationName = backport.text(R.strings.nations.dyn(NAMES[nationID])())
            result.append(backport.text(R.strings.messenger.serviceChannelMessages.specialReward.nationalBlueprints(), nationName=nationName, fragmentsCount=fragmentsCount))

        if universalFragments:
            fragmentsCount = backport.getIntegralFormat(universalFragments)
            result.append(backport.text(R.strings.messenger.serviceChannelMessages.specialReward.intelligenceBlueprints(), fragmentsCount=fragmentsCount))
        return result

    def __extractExcludedItems(self, data):
        excludeFilters = (
         self.__battleMattersController.isBattleMattersQuestID,
         self.__funRandomController.progressions.isProgressionExecutor,
         self.__winbackController.isWinbackQuest)
        excludedQuests = (qID for qID in data.get(bu'completedQuestIDs', set()) if any(excludeFilter(qID) for excludeFilter in excludeFilters))
        processingTypes = (u'blueprints', u'items')
        resultData = {rewardType: copy(data.get(rewardType, {})) for rewardType in processingTypes}
        for rewardType in processingTypes:
            for questID in excludedQuests:
                rewards = data[bu'detailedRewards'][questID].get(rewardType, {})
                for k, v in iteritems(rewards):
                    resultData[rewardType][k] -= v
                    if resultData[rewardType][k] <= 0:
                        resultData[rewardType].pop(k)

            if not resultData[rewardType]:
                resultData.pop(rewardType)

        return resultData


class BattleResultsFormatter(WaitItemsSyncFormatter):
    __rankedController = dependency.descriptor(IRankedBattlesController)
    __battleRoyaleController = dependency.descriptor(IBattleRoyaleController)
    __lobbyContext = dependency.descriptor(ILobbyContext)
    __battleRoyaleProgressionCtrl = dependency.descriptor(IBRProgressionOnTokensController)
    __eventsCache = dependency.descriptor(IEventsCache)
    __restBonusCtrl = dependency.descriptor(IRestBonusController)
    _battleResultKeys = {(-1): bu'battleDefeatResult', 
       0: bu'battleDrawGameResult', 
       1: bu'battleVictoryResult'}
    __FLResultsKeys = {(SCENARIO_RESULT.LOSE): bu'FLBattleDefeatResult', 
       (SCENARIO_RESULT.PARTIAL): bu'FLBattleDrawGameResult', 
       (SCENARIO_RESULT.WIN): bu'FLBattleVictoryResult'}
    __BRResultKeys = {(-1): bu'battleRoyaleDefeatResult', 
       0: bu'battleRoyaleDefeatResult', 
       1: bu'battleRoyaleVictoryResult'}
    __StPatrickKeys = {(-1): bu'stPatrickDefeatResult', 
       0: bu'stPatrickDefeatResult', 
       1: bu'stPatrickVictoryResult'}
    __MTResultKeys = {(SCENARIO_RESULT.LOSE): bu'mapsTrainingDefeatResult', 
       (SCENARIO_RESULT.WIN): bu'mapsTrainingVictoryResult'}
    __goldTemplateKey = bu'battleResultGold'
    __questsTemplateKey = bu'battleQuests'

    def isNotify(self):
        return True

    @adisp_async
    @adisp_process
    def format(self, message, callback):
        isSynced = yield self._waitForSyncItems()
        if message.data and isSynced:
            battleResults = message.data
            arenaTypeID = battleResults.get(bu'arenaTypeID', 0)
            if arenaTypeID > 0 and arenaTypeID in ArenaType.g_cache:
                arenaType = ArenaType.g_cache[arenaTypeID]
            else:
                arenaType = None
            arenaCreateTime = battleResults.get(bu'arenaCreateTime', None)
            if arenaCreateTime and arenaType:
                result = self._formatMessages(message, arenaType, arenaCreateTime)
                callback(result)
            else:
                callback([MessageData(None, None)])
        else:
            callback([MessageData(None, None)])
        return

    @staticmethod
    def _getBattleTypeDescr(data):
        kwargs = collectModeNameKwargsByBonusType(data.get(bu'bonusType') or {})
        return backport.text(R.strings.menu.loading.battleTypes.num(data.get(bu'guiType'))(), **kwargs)

    def _formatMessages(self, message, arenaType, arenaCreateTime):
        battleResults = message.data
        ctx = {bu'arenaName': (i18n.makeString(arenaType.name)), 
           bu'vehicleNames': bu'N/A', 
           bu'xp': bu'', 
           (Currency.CREDITS): bu''}
        templateName, formatData = self._prepareFormatData(message)
        ctx.update(formatData)
        bgIconSource = None
        arenaUniqueID = battleResults.get(bu'arenaUniqueID', 0)
        formatted = g_settings.msgTemplates.format(templateName, ctx=ctx, data={bu'timestamp': arenaCreateTime, 
           bu'savedData': arenaUniqueID}, bgIconSource=bgIconSource)
        formattedSpecialReward = FormatSpecialReward().getString(message)
        settings = self._getGuiSettings(message, templateName)
        settings.showAt = BigWorld.time()
        messages = []
        if formattedSpecialReward:
            messages.append(MessageData(formattedSpecialReward, settings))
        messages.append(MessageData(formatted, settings))
        text, data = self._getFairplayData(message)
        if text is not None and data is not None:
            formatter = ClientSysMessageFormatter()
            for fairplayMessage in formatter.format(text, data):
                messages.append(fairplayMessage)

        return messages

    def _getBattleResultsKey(self, battleResults):
        return battleResults.get(bu'isWinner', 0)

    def _getFairplayData(self, message):
        arenaTypeID = message.data.get(bu'arenaTypeID', 0)
        if arenaTypeID > 0 and arenaTypeID in ArenaType.g_cache:
            arenaType = ArenaType.g_cache[arenaTypeID]
        else:
            arenaType = None
        arenaCreateTime = message.data.get(bu'arenaCreateTime', None)
        fairplayViolations = message.data.get(bu'fairplayViolations', None)
        bonusType = message.data.get(bu'bonusType')
        if not arenaCreateTime or not arenaType or bonusType in FAIRPLAY_EXCLUDED_ARENA_BONUS_TYPES or fairplayViolations is None or fairplayViolations[:2] == (0,
                                                                                                                                                                0):
            return (None, None)
        restriction = message.data.get(bu'restriction', None)
        banDuration = restriction[1] if restriction else 0
        extraData = restriction[2] if restriction else {}
        arenaTimeStr = TimeFormatter.getActualMsgTimeStr(arenaCreateTime)
        penaltyType, violationName, isAFKPenalty = getPenaltyTypeAndViolationName(fairplayViolations, banDuration)
        punishmentReason = backport.text(getFairplayViolationLocale(violationName))
        banDurationStr = getTillTimeByResource(banDuration, R.strings.dialogs.punishmentWindow.time, removeLeadingZeros=True)
        savedData = {(FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA.ARENA_BONUS_TYPE): bonusType, 
           (FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA.PENALTY_TYPE): penaltyType, 
           (FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA.ARENA_TYPE_ID): arenaTypeID, 
           (FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA.ARENA_TIME): arenaTimeStr, 
           (FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA.PUNISHMENT_REASON): punishmentReason, 
           (FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA.BAN_DURATION): banDurationStr, 
           (FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA.IS_AFK_VIOLATION): isAFKPenalty}
        banExpires = extraData.get(bu'expiryTime', 0)
        battleTypeDescr = self._getBattleTypeDescr(message.data)
        banExpiryDate = backport.getShortDateFormat(banExpires)
        banExpiryTime = backport.getShortTimeFormat(banExpires)
        text = backport.text(R.strings.messenger.serviceChannelMessages.fairplayViolation.text.dyn(penaltyType.value)(), reason=punishmentReason, mode=battleTypeDescr, date=backport.text(R.strings.messenger.serviceChannelMessages.fairplayViolation.banDueDate(), date=banExpiryDate, time=banExpiryTime))
        messageData = {bu'title': (backport.text(R.strings.messenger.serviceChannelMessages.fairplayViolation.title.dyn(penaltyType.value)()))}
        return (
         text, [SM_TYPE.FairplayViolation.name(), NotificationPriorityLevel.MEDIUM, messageData, savedData])

    def _prepareFormatData(self, message):
        battleResults = message.data
        ctx = {}
        vehicleNames = {intCD: self._itemsCache.items.getItemByCD(intCD) for intCD in battleResults.get(bu'playerVehicles', {}).keys()}
        ctx[bu'vehicleNames'] = (bu', ').join(map(operator.attrgetter(bu'userName'), sorted(vehicleNames.values())))
        detailedRewards = battleResults.get(bu'detailedRewards', {})
        xp = battleResults.get(bu'xp')
        bonusType = battleResults.get(bu'bonusType', 0)
        bonusCapsOverrides = battleResults.get(bu'bonusCapsOverrides')
        xp += self._getAdditionalBonusValue(detailedRewards, bu'xp')
        if xp or BONUS_CAPS.checkAny(bonusType, BONUS_CAPS.XP, specificOverrides=bonusCapsOverrides):
            ctx[bu'xp'] = bu'<br/>' + backport.text(R.strings.messenger.serviceChannelMessages.battleResults.experience(), text_styles.expText(backport.getIntegralFormat(xp)))
        battleResKey = self._getBattleResultsKey(battleResults)
        ctx[bu'xpEx'] = self.__makeXpExString(xp, battleResKey, battleResults.get(bu'xpPenalty', 0), battleResults)
        ctx[Currency.GOLD] = self.__makeGoldString(battleResults.get(Currency.GOLD, 0))
        accCredits = battleResults.get(Currency.CREDITS) - battleResults.get(bu'creditsToDraw', 0)
        accCredits += self._getAdditionalBonusValue(detailedRewards, Currency.CREDITS)
        if accCredits or BONUS_CAPS.checkAny(bonusType, BONUS_CAPS.CREDITS, specificOverrides=bonusCapsOverrides):
            ctx[Currency.CREDITS] = bu'<br/>' + backport.text(R.strings.messenger.serviceChannelMessages.battleResults.credits(), text_styles.credits(self.__makeCurrencyString(Currency.CREDITS, accCredits)))
        ctx[bu'piggyBank'] = self.__makePiggyBankString(battleResults.get(bu'piggyBank'))
        accCrystal = battleResults.get(Currency.CRYSTAL)
        ctx[bu'crystalStr'] = bu''
        if accCrystal:
            ctx[Currency.CRYSTAL] = self.__makeCurrencyString(Currency.CRYSTAL, accCrystal)
            ctx[bu'crystalStr'] = g_settings.htmlTemplates.format(bu'battleResultCrystal', {(Currency.CRYSTAL): (ctx[Currency.CRYSTAL])})
        accEventCoin = battleResults.get(Currency.EVENT_COIN)
        ctx[bu'eventCoinStr'] = bu''
        if accEventCoin:
            ctx[Currency.EVENT_COIN] = self.__makeCurrencyString(Currency.EVENT_COIN, accEventCoin)
            ctx[bu'eventCoinStr'] = g_settings.htmlTemplates.format(bu'battleResultEventCoin', {(Currency.EVENT_COIN): (ctx[Currency.EVENT_COIN])})
        accBpcoin = battleResults.get(Currency.BPCOIN)
        ctx[bu'bpcoinStr'] = bu''
        if accBpcoin:
            ctx[Currency.BPCOIN] = self.__makeCurrencyString(Currency.BPCOIN, accBpcoin)
            ctx[bu'bpcoinStr'] = g_settings.htmlTemplates.format(bu'battleResultBpcoin', {(Currency.BPCOIN): (ctx[Currency.BPCOIN])})
        accEqCoin = battleResults.get(Currency.EQUIP_COIN)
        ctx[bu'equipCoinStr'] = bu''
        if accEqCoin:
            ctx[Currency.EQUIP_COIN] = self.__makeCurrencyString(Currency.EQUIP_COIN, accEqCoin)
            ctx[bu'equipCoinStr'] = g_settings.htmlTemplates.format(bu'battleResultEquipCoin', {(Currency.EQUIP_COIN): (ctx[Currency.EQUIP_COIN])})
        ctx[bu'creditsEx'] = self.__makeCreditsExString(accCredits, battleResults.get(bu'creditsPenalty', 0), battleResults.get(bu'creditsContributionIn', 0), battleResults.get(bu'creditsContributionOut', 0))
        platformCurrencies = battleResults.get(bu'currencies', {})
        if platformCurrencies:
            ctx[bu'platformCurrencyStr'] = bu'<br/>' + (bu'<br/>').join(g_settings.htmlTemplates.format(bu'platformCurrency', {bu'msg': (backport.text(R.strings.messenger.platformCurrencyMsg.received.dyn(currency)())), bu'count': (backport.getIntegralFormat(countDict.get(bu'count', 0)))}) for currency, countDict in iteritems(platformCurrencies))
        else:
            ctx[bu'platformCurrencyStr'] = bu''
        guiType = battleResults.get(bu'guiType', 0)
        ctx[bu'achieves'], ctx[bu'badges'] = self.__makeAchievementsAndBadgesStrings(battleResults)
        ctx[bu'rankedProgress'] = self.__makeRankedFlowStrings(battleResults)
        ctx[bu'rankedBonusBattles'] = self.__makeRankedBonusString(battleResults)
        ctx[bu'battlePassProgress'] = self.__makeBattlePassProgressionString(guiType, battleResults)
        ctx[bu'commendations'] = self.__makeCommendationsString(battleResults)
        ctx[bu'lock'] = self.__makeVehicleLockString(vehicleNames, battleResults)
        ctx[bu'quests'] = self.__makeQuestsAchieve(message)
        team = battleResults.get(bu'team', 0)
        if guiType in (ARENA_GUI_TYPE.FORT_BATTLE_2, ARENA_GUI_TYPE.SORTIE_2):
            if battleResKey == 0:
                winnerIfDraw = battleResults.get(bu'winnerIfDraw')
                if winnerIfDraw:
                    battleResKey = 1 if winnerIfDraw == team else -1
        if guiType == ARENA_GUI_TYPE.BATTLE_ROYALE:
            ctx[bu'brcoin'] = self.__makeBRCoinString(battleResults)
            ctx[bu'stpcoin'] = self.__makeSTPCoinString(battleResults)
            ctx[bu'brAwardTokens'] = self.__makeBRProgressionTokenString(battleResults)
            if self.__battleRoyaleController.isStPatrick():
                battleResultKeys = self.__StPatrickKeys
            else:
                battleResultKeys = self.__BRResultKeys
        elif guiType == ARENA_GUI_TYPE.MAPS_TRAINING:
            ctx = self.__makeMapsTrainingMsgCtx(battleResults, ctx)
            battleResKey = battleResults.get(bu'mtScenarioResult')
            battleResultKeys = self.__MTResultKeys
        elif guiType in (ARENA_GUI_TYPE.EPIC_BATTLE, ARENA_GUI_TYPE.EPIC_TRAINING):
            self.__makeFLModifierString(battleResults, ctx)
            battleResultKeys = self.__FLResultsKeys
        else:
            battleResultKeys = self._battleResultKeys
        templateName = battleResultKeys[battleResKey]
        return (
         templateName, ctx)

    def __makeFLModifierString(self, battleResults, ctx):
        from frontline.gui.frontline_helpers import FLBattleTypeDescription
        ctx[bu'modifierName'] = backport.text(R.strings.fl_common.battleType.title.wrapper(), name=FLBattleTypeDescription.getTitle(battleResults.get(bu'reservesModifier')))
        return ctx

    def _getAdditionalBonusValue(self, detailedRewards, bonusName):
        return 0

    def __makeMapsTrainingMsgCtx(self, battleResults, ctx):
        vehTypeCompDescr = next(iter(battleResults[bu'playerVehicles']))
        vType = vehicles_core.getVehicleType(vehTypeCompDescr)
        vehicleClass = vehicles_core.getVehicleClassFromVehicleType(vType)
        team = battleResults[bu'team']
        vehTypeStr = backport.text(R.strings.maps_training.vehicleType.dyn(vehicleClass)())
        ctx[bu'baseStr'] = backport.text(R.strings.maps_training.baseNum()).format(base=team)
        ctx[bu'mtRewards'] = self.__makeMapsTrainingRewardsMsg(battleResults)
        ctx[bu'scenario'] = backport.text(R.strings.maps_training.scenarioTooltip.scenario.title()).format(num=SCENARIO_INDEXES[(team, vehicleClass)], vehicleType=vehTypeStr)
        return ctx

    def __makeMapsTrainingRewardsMsg(self, battleResults):
        if not battleResults.get(bu'mtCanGetRewards'):
            return g_settings.htmlTemplates.format(bu'mtRewardGot')
        rewards = []
        creditsReward = battleResults.get(bu'credits', 0)
        creditsXMLString = bu'mtCreditsHighlight' if creditsReward else bu'mtCredits'
        rewards.append(g_settings.htmlTemplates.format(creditsXMLString, ctx={bu'credits': (self.__makeCurrencyString(Currency.CREDITS, creditsReward))}))
        freeXP = battleResults.get(bu'freeXP', 0)
        if freeXP:
            rewards.append(g_settings.htmlTemplates.format(bu'mtFreeXP', ctx={bu'freeXP': (backport.getIntegralFormat(freeXP))}))
        questResults = QuestAchievesFormatter.formatQuestAchieves(battleResults, asBattleFormatter=True)
        if questResults:
            rewards.append(g_settings.htmlTemplates.format(bu'mtQuests', ctx={bu'quests': questResults}))
        return (bu'<br/>').join(rewards)

    def __makeQuestsAchieve(self, message):
        fmtMsg = QuestAchievesFormatter.formatQuestAchieves(message.data, asBattleFormatter=True)
        if fmtMsg is not None:
            return g_settings.htmlTemplates.format(bu'battleQuests', {bu'achieves': fmtMsg})
        else:
            return bu''

    def __makeVehicleLockString(self, vehicleNames, battleResults):
        locks = []
        for vehIntCD, battleResult in iteritems(battleResults.get(bu'playerVehicles', {})):
            expireTime = battleResult.get(bu'vehTypeUnlockTime', 0)
            if not expireTime:
                continue
            vehicleName = vehicleNames.get(vehIntCD)
            if vehicleName is None:
                continue
            locks.append(g_settings.htmlTemplates.format(bu'battleResultLocks', ctx={bu'vehicleName': vehicleName, 
               bu'expireTime': (TimeFormatter.getLongDatetimeFormat(expireTime))}))

        return (bu', ').join(locks)

    def __makeXpExString(self, xp, battleResKey, xpPenalty, battleResults):
        if not xp:
            return bu''
        exStrings = []
        if xpPenalty > 0:
            exStrings.append(backport.text(R.strings.messenger.serviceChannelMessages.battleResults.penaltyForDamageAllies(), backport.getIntegralFormat(xpPenalty)))
        if battleResKey == 1:
            xpFactorStrings = []
            xpFactor = battleResults.get(bu'dailyXPFactor', 1) + self.__getRestBonusXPFactor(battleResults)
            if xpFactor > 1:
                xpFactorStrings.append(backport.text(R.strings.messenger.serviceChannelMessages.battleResults.doubleXpFactor()) % int(xpFactor))
            if xpFactorStrings:
                exStrings.append((bu', ').join(xpFactorStrings))
        if exStrings:
            return (bu' ({0:s})').format((bu'; ').join(exStrings))
        return bu''

    def __getRestBonusXPFactor(self, battleResults):
        allQuests = self.__eventsCache.getAllQuests(filterFunc=self.__restBonusCtrl.isRestBonusQuestID)
        factor, _ = getRestBonusData(battleResults.get(bu'completedQuestIDs', []), allQuests)
        return factor

    def __makeCreditsExString(self, accCredits, creditsPenalty, creditsContributionIn, creditsContributionOut):
        if not accCredits:
            return bu''
        formatter = getBWFormatter(Currency.CREDITS)
        exStrings = []
        penalty = sum([
         creditsPenalty,
         creditsContributionOut])
        if penalty > 0:
            exStrings.append(backport.text(R.strings.messenger.serviceChannelMessages.battleResults.penaltyForDamageAllies(), formatter(penalty)))
        if creditsContributionIn > 0:
            exStrings.append(backport.text(R.strings.messenger.serviceChannelMessages.battleResults.contributionForDamageAllies(), formatter(creditsContributionIn)))
        if exStrings:
            return (bu' ({0:s})').format((bu'; ').join(exStrings))
        return bu''

    def __makeGoldString(self, gold):
        if not gold:
            return bu''
        formatter = getBWFormatter(Currency.GOLD)
        return g_settings.htmlTemplates.format(self.__goldTemplateKey, {(Currency.GOLD): (formatter(gold))})

    def __makeCurrencyString(self, currency, credit):
        formatter = getBWFormatter(currency)
        return formatter(credit)

    def __makeAchievementsAndBadgesStrings(self, battleResults):
        popUpRecords = []
        popUpRecordNames = set()
        badges = []
        for vehBattleResults in itervalues(battleResults.get(bu'playerVehicles', {})):
            for recordIdx, value in vehBattleResults.get(bu'popUpRecords', []):
                recordName = DB_ID_TO_RECORD[recordIdx]
                if recordName in IGNORED_BY_BATTLE_RESULTS:
                    continue
                block, name = recordName
                if block == BADGES_BLOCK:
                    badges.append(name)
                else:
                    achieve = getAchievementFactory(recordName).create(value=value)
                    if achieve is not None and recordName not in popUpRecordNames:
                        popUpRecordNames.add(recordName)
                        popUpRecords.append(achieve)

            if bu'markOfMastery' in vehBattleResults and vehBattleResults[bu'markOfMastery'] > 0:
                popUpRecords.append(getAchievementFactory((ACHIEVEMENT_BLOCK.TOTAL, bu'markOfMastery')).create(value=vehBattleResults[bu'markOfMastery']))

        achievementsStrings = [a.getUserName() for a in sorted(popUpRecords)]
        raresStrings = _getRaresAchievementsStrings(battleResults)
        if raresStrings:
            achievementsStrings.extend(raresStrings)
        achievementsBlock = bu''
        if achievementsStrings:
            achievementsBlock = g_settings.htmlTemplates.format(bu'battleResultAchieves', {bu'achieves': ((bu', ').join(achievementsStrings))})
        badgesBlock = bu''
        if badges:
            badgesStr = (bu', ').join([backport.text(R.strings.badge.dyn((bu'badge_{}').format(badgeID))()) for badgeID in badges])
            badgesBlock = bu'<br/>' + g_settings.htmlTemplates.format(bu'badgeAchievement', {bu'badges': badgesStr})
        return (achievementsBlock, badgesBlock)

    def __makeRankedFlowStrings(self, battleResults):
        rankedProgressStrings = []
        if battleResults.get(bu'guiType', 0) == ARENA_GUI_TYPE.RANKED:
            rankInfo = PostBattleRankInfo.fromDict(battleResults)
            stateChange = self.__rankedController.getRankChangeStatus(rankInfo)
            if stateChange in (RankChangeStates.QUAL_EARNED, RankChangeStates.QUAL_UNBURN_EARNED):
                stateChange = RankChangeStates.DIVISION_EARNED
            shortcut = R.strings.messenger.serviceChannelMessages.battleResults
            stateChangeResID = shortcut.rankedState.dyn(stateChange)()
            if stateChange == RankChangeStates.DIVISION_EARNED:
                divisionNumber = backport.text(shortcut.divisions.dyn(self.__rankedController.getDivision(rankInfo.accRank + 1).getUserID())())
                stateChangeStr = backport.text(stateChangeResID, divisionNumber=divisionNumber)
            elif stateChange in (RankChangeStates.RANK_LOST, RankChangeStates.RANK_EARNED):
                rankID = rankInfo.prevAccRank
                if stateChange == RankChangeStates.RANK_EARNED:
                    rankID = rankInfo.accRank
                division = self.__rankedController.getDivision(rankID)
                rankName = division.getRankUserName(rankID)
                divisionName = division.getUserName()
                stateChangeStr = backport.text(stateChangeResID, rankName=rankName, divisionName=divisionName)
            else:
                stateChangeStr = backport.text(stateChangeResID)
                isWin = battleResults.get(bu'isWinner', 0) > 0
                if stateChange == RankChangeStates.NOTHING_CHANGED and isWin:
                    stateChangeStr = backport.text(shortcut.rankedState.stageNotEarned())
                shieldState = rankInfo.shieldState
                if shieldState == RANKEDBATTLES_ALIASES.SHIELD_LOSE:
                    stateChangeStr = backport.text(shortcut.rankedState.shieldLose())
            rankedProgressStrings.append(stateChangeStr)
        rankedProgressBlock = bu''
        if rankedProgressStrings:
            rankedProgressBlock = g_settings.htmlTemplates.format(bu'battleResultRankedProgress', {bu'rankedProgress': ((bu', ').join(rankedProgressStrings))})
        return rankedProgressBlock

    def __makeRankedBonusString(self, battleResults):
        bonusBattlesString = bu''
        if battleResults.get(bu'guiType', 0) == ARENA_GUI_TYPE.RANKED:
            rankInfo = PostBattleRankInfo.fromDict(battleResults)
            stateChange = self.__rankedController.getRankChangeStatus(rankInfo)
            bonusBattlesString = getBonusBattlesIncome(R.strings.messenger.serviceChannelMessages.battleResults.rankedBonusBattles, rankInfo.stepsBonusBattles, rankInfo.efficiencyBonusBattles, stateChange == RankChangeStates.LEAGUE_EARNED)
        dailyBattles = battleResults.get(bu'rankedDailyBattles', 0)
        persistBattles = battleResults.get(bu'rankedBonusBattles', 0)
        questsBonusBattlesString = InvoiceReceivedFormatter.getRankedBonusBattlesString(persistBattles, dailyBattles)
        if questsBonusBattlesString:
            questsStrRes = R.strings.messenger.serviceChannelMessages.battleResults.rankedBonusBattles.quests()
            questsBonusBattlesString = backport.text(questsStrRes, bonusBattles=questsBonusBattlesString)
            bonusBattlesString = text_styles.concatStylesToSingleLine(bonusBattlesString, questsBonusBattlesString)
        rankedBonusBattlesBlock = bu''
        if bonusBattlesString:
            rankedBonusBattlesBlock = g_settings.htmlTemplates.format(bu'battleResultRankedBonusBattles', {bu'rankedBonusBattles': bonusBattlesString})
        return rankedBonusBattlesBlock

    def __makeBattlePassProgressionString(self, guiType, battleResults):
        battlePassString = bu''
        value = sum(points for points in itervalues(battleResults.get(bu'battlePassPoints', {}).get(bu'vehicles', {})))
        value += battleResults.get(bu'bpTopPoints', 0)
        if value > 0:
            if guiType == ARENA_GUI_TYPE.BATTLE_ROYALE:
                bonusType = battleResults.get(bu'bonusType', 0)
                if self.__battleRoyaleController.isBattlePassAvailable(bonusType):
                    battlePassString = backport.text(R.strings.messenger.serviceChannelMessages.BRbattleResults.battlePass(), pointsDiff=text_styles.neutral(value))
            else:
                battlePassString = backport.text(R.strings.messenger.serviceChannelMessages.battleResults.battlePass(), pointsDiff=text_styles.neutral(value))
        if not battlePassString:
            return bu''
        return g_settings.htmlTemplates.format(bu'battlePass', ctx={bu'battlePassProgression': battlePassString})

    def __makeCommendationsString(self, battleResults):
        commendationsReceived = battleResults.get(bu'commendationsReceived', 0)
        if not commendationsReceived:
            return bu''
        return g_settings.htmlTemplates.format(bu'commendations', ctx={bu'commendationsReceived': commendationsReceived})

    def __makePiggyBankString(self, credits_):
        if not credits_:
            return bu''
        return g_settings.htmlTemplates.format(bu'piggyBank', ctx={bu'credits': (self.__makeCurrencyString(Currency.CREDITS, credits_))})

    def __makeBRCoinString(self, battleResults):
        value = battleResults.get(Currency.BRCOIN, 0) + self.__getCoinsQuestBonus(battleResults, Currency.BRCOIN)
        if value:
            text = backport.text(R.strings.messenger.serviceChannelMessages.BRbattleResults.battleRoyaleBrCoin(), value=text_styles.neutral(value))
            return g_settings.htmlTemplates.format(bu'battleResultBrcoin', ctx={bu'brcoin': text})
        return bu''

    def __makeSTPCoinString(self, battleResults):
        value = battleResults.get(Currency.STPCOIN, 0) + self.__getCoinsQuestBonus(battleResults, Currency.STPCOIN)
        if value:
            text = backport.text(R.strings.messenger.serviceChannelMessages.BRbattleResults.battleRoyaleStpCoin(), value=text_styles.stPatrick(value))
            return g_settings.htmlTemplates.format(bu'battleResultStpcoin', ctx={bu'stpcoin': text})
        return bu''

    def __getCoinsQuestBonus(self, battleResults, currencyCode):
        questBonus = 0
        allQuests = self.__eventsCache.getAllQuests()
        for qID in battleResults.get(bu'completedQuestIDs', []):
            quest = allQuests.get(qID)
            if quest is None:
                continue
            for bonus in quest.getBonuses(bu'currencies'):
                if bonus.getCode() == currencyCode:
                    questBonus += bonus.getCount()

        return questBonus

    def __makeBRProgressionTokenString(self, battleResults):
        progressionTokenName = bu''
        if self.__battleRoyaleProgressionCtrl.isEnabled:
            progressionTokenName = self.__battleRoyaleProgressionCtrl.progressionToken
        value = battleResults.get(bu'brAwardTokens', {}).get(progressionTokenName, {}).get(bu'count', 0) + self.__getBrProgressionTokenQuestBonus(battleResults.get(bu'completedQuestIDs', []))
        if value:
            text = bu'<br/>' + backport.text(R.strings.messenger.serviceChannelMessages.BRbattleResults.BRProgressionTitle(), value=text_styles.brProgressionToken(value))
            return text
        return bu''

    def __getBrProgressionTokenQuestBonus(self, completedQuestIDs):
        if not self.__battleRoyaleProgressionCtrl.isEnabled:
            return 0
        else:
            progressionTokenName = self.__battleRoyaleProgressionCtrl.progressionToken
            questBonus = 0
            allQuests = self.__eventsCache.getAllQuests()
            for qID in completedQuestIDs:
                quest = allQuests.get(qID)
                if quest is None:
                    continue
                for tokenBonus in quest.getBonuses(bu'tokens'):
                    questBonus += parseTokenBonusCount(tokenBonus, progressionTokenName)

            return questBonus


class AutoMaintenanceFormatter(WaitItemsSyncFormatter):
    itemsCache = dependency.descriptor(IItemsCache)
    __serviceChannelMessages = R.strings.messenger.serviceChannelMessages
    __messages = {(AUTO_MAINTENANCE_RESULT.NOT_ENOUGH_ASSETS): {(AUTO_MAINTENANCE_TYPE.REPAIR): (R.strings.messenger.serviceChannelMessages.autoRepairError()), 
                                                     (AUTO_MAINTENANCE_TYPE.LOAD_AMMO): (R.strings.messenger.serviceChannelMessages.autoLoadError()), 
                                                     (AUTO_MAINTENANCE_TYPE.EQUIP): (R.strings.messenger.serviceChannelMessages.autoEquipError()), 
                                                     (AUTO_MAINTENANCE_TYPE.EQUIP_BOOSTER): (R.strings.messenger.serviceChannelMessages.autoEquipBoosterError()), 
                                                     (AUTO_MAINTENANCE_TYPE.CUSTOMIZATION): (R.strings.messenger.serviceChannelMessages.autoRentStyleError())}, 
       (AUTO_MAINTENANCE_RESULT.OK): {(AUTO_MAINTENANCE_TYPE.REPAIR): (R.strings.messenger.serviceChannelMessages.autoRepairSuccess()), 
                                      (AUTO_MAINTENANCE_TYPE.LOAD_AMMO): (R.strings.messenger.serviceChannelMessages.autoLoadSuccess()), 
                                      (AUTO_MAINTENANCE_TYPE.EQUIP): (R.strings.messenger.serviceChannelMessages.autoEquipSuccess()), 
                                      (AUTO_MAINTENANCE_TYPE.EQUIP_BOOSTER): (R.strings.messenger.serviceChannelMessages.autoEquipBoosterSuccess()), 
                                      (AUTO_MAINTENANCE_TYPE.CUSTOMIZATION): (R.strings.messenger.serviceChannelMessages.autoRentStyleSuccess())}, 
       (AUTO_MAINTENANCE_RESULT.NOT_PERFORMED): {(AUTO_MAINTENANCE_TYPE.REPAIR): (R.strings.messenger.serviceChannelMessages.autoRepairSkipped()), 
                                                 (AUTO_MAINTENANCE_TYPE.LOAD_AMMO): (R.strings.messenger.serviceChannelMessages.autoLoadSkipped()), 
                                                 (AUTO_MAINTENANCE_TYPE.EQUIP): (R.strings.messenger.serviceChannelMessages.autoEquipSkipped()), 
                                                 (AUTO_MAINTENANCE_TYPE.EQUIP_BOOSTER): (R.strings.messenger.serviceChannelMessages.autoEquipBoosterSkipped()), 
                                                 (AUTO_MAINTENANCE_TYPE.CUSTOMIZATION): (R.strings.messenger.serviceChannelMessages.autoRentStyleSkipped())}, 
       (AUTO_MAINTENANCE_RESULT.DISABLED_OPTION): {(AUTO_MAINTENANCE_TYPE.REPAIR): (R.strings.messenger.serviceChannelMessages.autoRepairDisabledOption()), 
                                                   (AUTO_MAINTENANCE_TYPE.LOAD_AMMO): (R.strings.messenger.serviceChannelMessages.autoLoadDisabledOption()), 
                                                   (AUTO_MAINTENANCE_TYPE.EQUIP): (R.strings.messenger.serviceChannelMessages.autoEquipDisabledOption()), 
                                                   (AUTO_MAINTENANCE_TYPE.EQUIP_BOOSTER): (R.strings.messenger.serviceChannelMessages.autoEquipBoosterDisabledOption()), 
                                                   (AUTO_MAINTENANCE_TYPE.CUSTOMIZATION): (R.strings.messenger.serviceChannelMessages.autoRentStyleDisabledOption())}, 
       (AUTO_MAINTENANCE_RESULT.RENT_IS_OVER): {(AUTO_MAINTENANCE_TYPE.CUSTOMIZATION): (R.strings.messenger.serviceChannelMessages.autoRentStyleRentIsOver.text())}, 
       (AUTO_MAINTENANCE_RESULT.RENT_IS_ALMOST_OVER): {(AUTO_MAINTENANCE_TYPE.CUSTOMIZATION): (R.strings.messenger.serviceChannelMessages.autoRentStyleRentIsAlmostOverAutoprolongationOFF.text())}}
    __currencyTemplates = {(Currency.CREDITS): bu'PurchaseForCreditsSysMessage', 
       (Currency.GOLD): bu'PurchaseForGoldSysMessage', 
       (Currency.CRYSTAL): bu'PurchaseForCrystalSysMessage', 
       (Currency.EVENT_COIN): bu'PurchaseForEventCoinSysMessage', 
       (Currency.BPCOIN): bu'PurchaseForBpcoinSysMessage'}
    _overriddenMessages = {}

    def isNotify(self):
        return True

    @adisp_async
    @adisp_process
    def format(self, message, callback):
        isSynced = yield self._waitForSyncItems()
        if message.data and isSynced:
            vehicleCompDescr = message.data.get(bu'vehTypeCD', None)
            styleId = message.data.get(bu'styleID', None)
            result = message.data.get(bu'result', None)
            typeID = message.data.get(bu'typeID', None)
            cost = Money(*message.data.get(bu'cost', ()))
            if vehicleCompDescr is not None and result is not None and typeID is not None:
                vehicle = self.itemsCache.items.getItemByCD(vehicleCompDescr)
                if typeID == AUTO_MAINTENANCE_TYPE.REPAIR:
                    formatMsgType = bu'RepairSysMessage'
                else:
                    formatMsgType = self._getTemplateByCurrency(cost.getCurrency(byWeight=False))
                msgTmplKey = self._overriddenMessages.get(result, {}).get(typeID, None)
                if msgTmplKey is None:
                    msgTmplKey = self.__messages[result].get(typeID)
                msgArgs = None
                data = None
                if result in (AUTO_MAINTENANCE_RESULT.RENT_IS_OVER, AUTO_MAINTENANCE_RESULT.RENT_IS_ALMOST_OVER):
                    cc = vehicles_core.g_cache.customization20()
                    style = cc.styles.get(styleId, None)
                    if style:
                        styleName = style.userString
                        vehName = vehicle.shortUserName
                        data = {bu'savedData': {bu'styleIntCD': (style.compactDescr), 
                                           bu'vehicleIntCD': vehicleCompDescr, 
                                           bu'toStyle': True}}
                        if result == AUTO_MAINTENANCE_RESULT.RENT_IS_ALMOST_OVER and vehicle.isAutoRentStyle:
                            msgTmplKey = R.strings.messenger.serviceChannelMessages.autoRentStyleRentIsAlmostOverAutoprolongationON.text()
                            msgArgs = (
                             vehName, styleName, style.rentCount)
                        else:
                            msgArgs = (
                             styleName, vehName)
                else:
                    vehName = vehicle.userName
                    msgArgs = (vehName,)
                if msgArgs is not None:
                    msgTmpl = backport.text(msgTmplKey)
                    if not msgTmpl:
                        _logger.warning(bu'Invalid typeID field in message: %s', message)
                        callback([MessageData(None, None)])
                    else:
                        msg = msgTmpl % msgArgs
                else:
                    msg = bu''
                priorityLevel = NotificationPriorityLevel.MEDIUM
                if result == AUTO_MAINTENANCE_RESULT.OK:
                    priorityLevel = NotificationPriorityLevel.LOW
                    templateName = formatMsgType
                elif result == AUTO_MAINTENANCE_RESULT.NOT_ENOUGH_ASSETS:
                    templateName = bu'ErrorSysMessage'
                elif result == AUTO_MAINTENANCE_RESULT.RENT_IS_OVER:
                    templateName = bu'RentOfStyleIsExpiredSysMessage'
                elif result == AUTO_MAINTENANCE_RESULT.RENT_IS_ALMOST_OVER:
                    if vehicle.isAutoRentStyle:
                        templateName = bu'RentOfStyleIsAlmostExpiredAutoprolongationONSysMessage'
                    else:
                        templateName = bu'RentOfStyleIsAlmostExpiredAutoprolongationOFFSysMessage'
                elif result == AUTO_MAINTENANCE_RESULT.DISABLED_OPTION:
                    templateName = bu'ErrorSysMessage'
                else:
                    templateName = bu'WarningSysMessage'
                if result == AUTO_MAINTENANCE_RESULT.OK:
                    msg += shared_fmts.formatPrice(cost.toAbs(), ignoreZeros=True) + bu'.'
                formatted = g_settings.msgTemplates.format(templateName, {bu'text': msg}, data=data)
                settings = self._getGuiSettings(message, priorityLevel=priorityLevel, messageType=message.type, messageSubtype=result)
                callback([MessageData(formatted, settings)])
            else:
                callback([MessageData(None, None)])
        else:
            callback([MessageData(None, None)])
        return

    def _getTemplateByCurrency(self, currency):
        return self.__currencyTemplates.get(currency, bu'PurchaseForCreditsSysMessage')


class AchievementFormatter(ServiceChannelFormatter):
    _HIDDEN_ACHIEVES = {
     COLLECTOR20_MEDAL_ID}
    _HIDDEN_BADGE_IDS = set(COLLECTOR20_BADGE_IDS)

    def isNotify(self):
        return True

    def isAsync(self):
        return True

    def canBeEmpty(self):
        return True

    @adisp_async
    @adisp_process
    def format(self, message, callback):
        yield lambda callback: callback(True)
        achievesList, badgesList = [], []
        achieves = message.data.get(bu'popUpRecords')
        if achieves is not None:
            for (block, name), value in iteritems(achieves):
                if block in ALLOWED_ACHIEVEMENT_TYPES:
                    continue
                if block == BADGES_BLOCK:
                    if name in self._HIDDEN_BADGE_IDS:
                        continue
                    badgesList.append(backport.text(R.strings.badge.dyn((bu'badge_{}').format(name))()))
                elif name not in self._HIDDEN_ACHIEVES:
                    achieve = getAchievementFactory((block, name)).create(value)
                    if achieve is not None:
                        achievesList.append(achieve.getUserName())
                    else:
                        achievesList.append(backport.text(R.strings.achievements.dyn(name)()))

        rares = [rareID for rareID in message.data.get(bu'rareAchievements', []) if rareID > 0]
        raresList = _processRareAchievements(rares)
        achievesList.extend(raresList)
        if not achievesList:
            callback([MessageData(None, None)])
            return
        else:
            formatted = g_settings.msgTemplates.format(bu'achievementReceived', {bu'achieves': ((bu', ').join(achievesList))})
            if badgesList:
                badgesBlock = g_settings.htmlTemplates.format(bu'badgeAchievement', {bu'badges': ((bu', ').join(badgesList))})
                formatted = EOL.join([formatted, badgesBlock])
            callback([MessageData(formatted, self._getGuiSettings(message, bu'achievementReceived'))])
            return


class CurrencyUpdateFormatter(ServiceChannelFormatter):
    _AUCTION_EMITTER_ID = 3382 if constants.IS_CHINA else 3761
    _EMITTER_ID_TO_TITLE = {_AUCTION_EMITTER_ID: (R.strings.messenger.serviceChannelMessages.currencyUpdate.integratedAuction()), 
       2524: (R.strings.messenger.serviceChannelMessages.currencyUpdate.battlepass())}
    _DEFAULT_TITLE = R.strings.messenger.serviceChannelMessages.currencyUpdate.financial_transaction()
    __FREE_XP_ICON = bu'freeXPSmallIcon'
    __WDR_COIN_ICON = bu'wdrcoinIcon'
    __CURRENCY_ICONS = {(CURRENCIES_CONSTANTS.FREE_XP): __FREE_XP_ICON, 
       (CURRENCIES_CONSTANTS.WDR_COIN): __WDR_COIN_ICON}
    _CURRENCY_TO_STYLE = {(CURRENCIES_CONSTANTS.FREE_XP): (text_styles.expText), 
       (CurrencyBP.TALER.value): (text_styles.bptaler)}

    def format(self, message, *args):
        data = message.data
        currencyCode = data[bu'currency_name']
        amountDelta = data[bu'amount_delta']
        transactionTime = data[bu'date']
        emitterID = data.get(bu'emitterID')
        if currencyCode and amountDelta and transactionTime:
            xmlKey = bu'currencyUpdate'
            formatted = g_settings.msgTemplates.format(xmlKey, ctx={bu'title': (backport.text(self._EMITTER_ID_TO_TITLE.get(emitterID, self._DEFAULT_TITLE))), 
               bu'date': (TimeFormatter.getLongDatetimeFormat(transactionTime)), 
               bu'currency': (self.__getCurrencyString(currencyCode, amountDelta)), 
               bu'amount': (self.__getCurrencyStyle(currencyCode)(getBWFormatter(currencyCode)(abs(amountDelta))))}, data={bu'icon': (self.__CURRENCY_ICONS.get(currencyCode, currencyCode.title() + bu'Icon'))})
            return [
             MessageData(formatted, self._getGuiSettings(message, xmlKey))]
        else:
            return [
             MessageData(None, None)]

    def __ifPlatformCurrency(self, currencyCode):
        return currencyCode not in Currency.ALL + (CURRENCIES_CONSTANTS.FREE_XP,)

    def __getCurrencyString(self, currencyCode, amountDelta):
        if self.__ifPlatformCurrency(currencyCode):
            return backport.text(R.strings.messenger.platformCurrencyMsg.dyn(bu'debited' if amountDelta < 0 else bu'received').dyn(currencyCode)())
        return backport.text(R.strings.messenger.serviceChannelMessages.currencyUpdate.dyn(bu'debited' if amountDelta < 0 else bu'received').dyn(currencyCode)())

    def __getCurrencyStyle(self, currencyCode):
        return self._CURRENCY_TO_STYLE.get(currencyCode, getStyle(currencyCode))


class GiftReceivedFormatter(ServiceChannelFormatter):
    __handlers = {bu'money': (
                 bu'_GiftReceivedFormatter__formatMoneyGiftMsg',
                 {1: bu'creditsReceivedAsGift', 
                    2: bu'goldReceivedAsGift', 
                    3: bu'creditsAndGoldReceivedAsGift', 
                    8: bu'eventCoinReceivedAsGift'}), 
       bu'xp': (u'_GiftReceivedFormatter__formatXPGiftMsg', u'xpReceivedAsGift'), 
       bu'premium': (u'_GiftReceivedFormatter__formatPremiumGiftMsg', u'premiumReceivedAsGift'), 
       bu'premium_plus': (u'_GiftReceivedFormatter__formatPremiumGiftMsg', u'tankPremiumReceivedAsGift'), 
       bu'item': (u'_GiftReceivedFormatter__formatItemGiftMsg', u'itemReceivedAsGift'), 
       bu'vehicle': (u'_GiftReceivedFormatter__formatVehicleGiftMsg', u'vehicleReceivedAsGift')}

    def format(self, message, *args):
        data = message.data
        giftType = data.get(bu'type')
        if giftType is not None:
            handlerName, templateKey = self.__handlers.get(giftType, (None, None))
            if handlerName is not None:
                formatted, templateKey = getattr(self, handlerName)(templateKey, data)
                return [
                 MessageData(formatted, self._getGuiSettings(message, templateKey))]
        return [
         MessageData(None, None)]

    def __formatMoneyGiftMsg(self, keys, data):
        result = (None, u'')
        ctx = {}
        idx = 0
        for i, currency in enumerate(Currency.ALL):
            value = data.get(currency, 0)
            if value > 0:
                formatter = getBWFormatter(currency)
                idx |= 1 << i
                ctx[currency] = formatter(value)

        if idx in keys:
            key = keys[idx]
            result = (
             g_settings.msgTemplates.format(keys[idx], ctx), key)
        return result

    def __formatXPGiftMsg(self, key, data):
        xp = data.get(bu'amount', 0)
        result = None
        if xp > 0:
            result = g_settings.msgTemplates.format(key, ctx={bu'freeXP': (backport.getIntegralFormat(xp))})
        return (
         result, key)

    def __formatPremiumGiftMsg(self, key, data):
        days = data.get(bu'amount', 0)
        result = None
        if days > 0:
            result = g_settings.msgTemplates.format(key, ctx={bu'days': days})
        return (
         result, key)

    def __formatItemGiftMsg(self, key, data):
        amount = data.get(bu'amount', 0)
        result = None
        itemTypeIdx = data.get(bu'itemTypeIdx')
        itemCompactDesc = data.get(bu'itemCD')
        if amount > 0 and itemTypeIdx is not None and itemCompactDesc is not None:
            result = g_settings.msgTemplates.format(key, ctx={bu'typeName': (getTypeInfoByIndex(itemTypeIdx)[bu'userString']), 
               bu'itemName': (vehicles_core.getItemByCompactDescr(itemCompactDesc).i18n.userString), 
               bu'amount': amount})
        return (
         result, key)

    def __formatVehicleGiftMsg(self, key, data):
        vCompDesc = data.get(bu'typeCD', None)
        result = None
        if vCompDesc is not None:
            result = g_settings.msgTemplates.format(key, ctx={bu'vehicleName': (getUserName(vehicles_core.getVehicleType(vCompDesc)))})
        return (
         result, key)


class InvoiceReceivedFormatter(WaitItemsSyncFormatter):
    __purchaseCache = dependency.descriptor(IPurchaseCache)
    __assetHandlers = {(INVOICE_ASSET.GOLD): bu'_formatAmount', 
       (INVOICE_ASSET.CREDITS): bu'_formatAmount', 
       (INVOICE_ASSET.CRYSTAL): bu'_formatAmount', 
       (INVOICE_ASSET.EVENT_COIN): bu'_formatAmount', 
       (INVOICE_ASSET.BPCOIN): bu'_formatAmount', 
       (INVOICE_ASSET.PREMIUM): bu'_formatAmount', 
       (INVOICE_ASSET.FREE_XP): bu'_formatAmount', 
       (INVOICE_ASSET.DATA): bu'_formatData', 
       (INVOICE_ASSET.PURCHASE): bu'_formatPurchase'}
    __currencyToInvoiceAsset = {(Currency.GOLD): (INVOICE_ASSET.GOLD), 
       (Currency.CREDITS): (INVOICE_ASSET.CREDITS), 
       (Currency.CRYSTAL): (INVOICE_ASSET.CRYSTAL), 
       (Currency.EVENT_COIN): (INVOICE_ASSET.EVENT_COIN), 
       (Currency.BPCOIN): (INVOICE_ASSET.BPCOIN), 
       (Currency.EQUIP_COIN): (INVOICE_ASSET.EQUIP_COIN)}
    __operationTemplateKeys = {(INVOICE_ASSET.GOLD): bu'goldAccruedInvoiceReceived', 
       (INVOICE_ASSET.CREDITS): bu'creditsAccruedInvoiceReceived', 
       (INVOICE_ASSET.CRYSTAL): bu'crystalAccruedInvoiceReceived', 
       (INVOICE_ASSET.EVENT_COIN): bu'eventCoinAccruedInvoiceReceived', 
       (INVOICE_ASSET.BPCOIN): bu'bpcoinAccruedInvoiceReceived', 
       (INVOICE_ASSET.PREMIUM): bu'premiumAccruedInvoiceReceived', 
       (INVOICE_ASSET.FREE_XP): bu'freeXpAccruedInvoiceReceived', 
       (INVOICE_ASSET.EQUIP_COIN): bu'equipCoinAccruedInvoiceReceived', 
       (INVOICE_ASSET.GOLD | 16): bu'goldDebitedInvoiceReceived', 
       (INVOICE_ASSET.CREDITS | 16): bu'creditsDebitedInvoiceReceived', 
       (INVOICE_ASSET.CRYSTAL | 16): bu'crystalDebitedInvoiceReceived', 
       (INVOICE_ASSET.EVENT_COIN | 16): bu'eventCoinDebitedInvoiceReceived', 
       (INVOICE_ASSET.BPCOIN | 16): bu'bpcoinDebitedInvoiceReceived', 
       (INVOICE_ASSET.PREMIUM | 16): bu'premiumDebitedInvoiceReceived', 
       (INVOICE_ASSET.FREE_XP | 16): bu'freeXpDebitedInvoiceReceived', 
       (INVOICE_ASSET.EQUIP_COIN | 16): bu'equipCoinDebitedInvoiceReceived'}
    __blueprintsTemplateKeys = {(BlueprintTypes.VEHICLE): (u'vehicleBlueprintsAccruedInvoiceReceived', u'vehicleBlueprintsDebitedInvoiceReceived'), 
       (BlueprintTypes.NATIONAL): (u'nationalBlueprintsAccruedInvoiceReceived', u'nationalBlueprintsDebitedInvoiceReceived'), 
       (BlueprintTypes.INTELLIGENCE_DATA): (u'intelligenceBlueprintsAccruedInvoiceReceived', u'intelligenceBlueprintsDebitedInvoiceReceived')}
    __messageTemplateKeys = {(INVOICE_ASSET.GOLD): bu'goldInvoiceReceived', 
       (INVOICE_ASSET.CREDITS): bu'creditsInvoiceReceived', 
       (INVOICE_ASSET.CRYSTAL): bu'crystalInvoiceReceived', 
       (INVOICE_ASSET.EVENT_COIN): bu'eventCoinInvoiceReceived', 
       (INVOICE_ASSET.BPCOIN): bu'bpcoinInvoiceReceived', 
       (INVOICE_ASSET.PREMIUM): bu'premiumInvoiceReceived', 
       (INVOICE_ASSET.FREE_XP): bu'freeXpInvoiceReceived', 
       (INVOICE_ASSET.DATA): bu'dataInvoiceReceived', 
       (INVOICE_ASSET.PURCHASE): bu'purchaseInvoiceReceived'}
    __INVALID_TYPE_ASSET = -1
    __auxMessagesHandlers = {(INVOICE_ASSET.DATA): bu'getInvoiceDataAuxMessages'}
    __DESTROY_PAIR_MODIFICATIONS_MSG_TEMPLATE = bu'DestroyAllPairsModifications'
    __goodiesCache = dependency.descriptor(IGoodiesCache)
    __eventsCache = dependency.descriptor(IEventsCache)

    @adisp_async
    @adisp_process
    def format(self, message, callback):
        isSynced = yield self._waitForSyncItems()
        formatted, settings = (None, None)
        mainMassage = MessageData(None, None)
        auxMassages = []
        if isSynced:
            data = message.data
            isDataSynced = yield self.__waitForSyncData(data)
            if isDataSynced:
                self.__prerocessRareAchievements(data)
                assetType = data.get(bu'assetType', self.__INVALID_TYPE_ASSET)
                handler = self.__assetHandlers.get(assetType)
                if handler is not None:
                    formatted = getattr(self, handler)(assetType, data)
                if formatted is not None:
                    settings = self._getGuiSettings(message, self._getMessageTemplateKey(assetType))
            else:
                assetType = self.__INVALID_TYPE_ASSET
                _logger.debug(bu'Message will not be shown!')
            mainMassage = MessageData(formatted, settings)
            auxMessagesHandler = self.__auxMessagesHandlers.get(assetType, None)
            if auxMessagesHandler is not None:
                auxMassages = getattr(self, auxMessagesHandler)(data)
        result = [
         mainMassage]
        result.extend(auxMassages)
        callback(result)
        return

    @classmethod
    def getBlueprintString(cls, blueprints):
        vehicleFragments, nationFragments, universalFragments = getUniqueBlueprints(blueprints)
        blueprintsString = []
        for fragmentCD, count in iteritems(vehicleFragments):
            ctx = cls.__getBlueprintContext(count)
            vehicleName = cls.__getVehicleName(fragmentCD)
            ctx[bu'vehicleName'] = vehicleName
            blueprintsString.append(cls.__formatBlueprintsString(BlueprintTypes.VEHICLE, count, ctx))

        for nationID, count in iteritems(nationFragments):
            ctx = cls.__getBlueprintContext(count)
            localizedNationName = backport.text(R.strings.nations.dyn(NAMES[nationID]).genetiveCase())
            ctx[bu'nationName'] = localizedNationName
            blueprintsString.append(cls.__formatBlueprintsString(BlueprintTypes.NATIONAL, count, ctx))

        if universalFragments:
            blueprintsString.append(cls.__formatBlueprintsString(BlueprintTypes.INTELLIGENCE_DATA, universalFragments, cls.__getBlueprintContext(universalFragments)))
        return (bu'<br>').join(blueprintsString)

    @classmethod
    def getVehiclesString(cls, vehicles, htmlTplPostfix=bu'InvoiceReceived'):
        addVehNames, removeVehNames, rentedVehNames = cls._getVehicleNames(vehicles)
        result = []
        if addVehNames:
            result.append(g_settings.htmlTemplates.format(bu'vehiclesAccrued' + htmlTplPostfix, ctx={bu'vehicles': ((bu', ').join(addVehNames))}))
        if removeVehNames:
            result.append(g_settings.htmlTemplates.format(bu'vehiclesDebited' + htmlTplPostfix, ctx={bu'vehicles': ((bu', ').join(removeVehNames))}))
        if rentedVehNames:
            result.append(g_settings.htmlTemplates.format(bu'vehiclesRented' + htmlTplPostfix, ctx={bu'vehicles': ((bu', ').join(rentedVehNames))}))
        return (bu'<br/>').join(result)

    def canBeEmpty(self):
        return True

    @classmethod
    def _getCustomizationCompensationString(cls, compensationMoney, strItemType, strItemName, amount, htmlTplPostfix):
        htmlTemplates = g_settings.htmlTemplates
        values = []
        result = bu''
        currencies = compensationMoney.getSetCurrencies(byWeight=True)
        for currency in currencies:
            key = (bu'{}Compensation').format(currency)
            values.append(htmlTemplates.format(key + htmlTplPostfix, ctx={bu'amount': (applyAll(currency, compensationMoney.get(currency)))}))

        if values:
            result = htmlTemplates.format(bu'customizationCompensation' + htmlTplPostfix, ctx={bu'type': strItemType, 
               bu'name': strItemName, 
               bu'amount': (str(amount)), 
               bu'compensation': ((bu', ').join(values))})
        return result

    @classmethod
    def getVehiclesCompensationString(cls, vehicles, htmlTplPostfix=bu'InvoiceReceived'):
        htmlTemplates = g_settings.htmlTemplates
        result = []
        for vehicleDict in vehicles:
            for vehCompDescr, vehData in iteritems(vehicleDict):
                vehicleName = cls.__getVehicleName(vehCompDescr)
                if vehicleName is None:
                    continue
                if bu'rentCompensation' in vehData:
                    comp = Money.makeFromMoneyTuple(vehData[bu'rentCompensation'])
                    currency = comp.getCurrency(byWeight=True)
                    formatter = getBWFormatter(currency)
                    key = (bu'{}RentCompensationReceived').format(currency)
                    ctx = {currency: (formatter(comp.get(currency))), bu'vehicleName': vehicleName}
                    result.append(htmlTemplates.format(key, ctx=ctx))
                if bu'customCompensation' in vehData:
                    itemNames = (
                     vehicleName,)
                    comp = Money.makeFromMoneyTuple(vehData[bu'customCompensation'])
                    result.append(cls._getCompensationString(comp, itemNames, htmlTplPostfix))

        if any(result):
            return (bu'<br/>').join(result)
        else:
            return bu''

    @classmethod
    def getCustomizationCompensationString(cls, customizationItem, htmlTplPostfix=bu'InvoiceReceived'):
        result = bu''
        if bu'customCompensation' not in customizationItem:
            return result
        customItemData = getCustomizationItemData(customizationItem[bu'id'], customizationItem[bu'custType'])
        strItemType = backport.text(R.strings.messenger.serviceChannelMessages.invoiceReceived.compensation.dyn(customItemData.guiItemType)())
        comp = Money.makeFromMoneyTuple(customizationItem[bu'customCompensation'])
        result = cls._getCustomizationCompensationString(comp, strItemType, customItemData.userName, customizationItem[bu'compensatedNumber'], htmlTplPostfix)
        return result

    @classmethod
    def getTankmenString(cls, tmen, dismiss=False):
        tmanUserStrings = []
        for tmanData in tmen:
            try:
                if isinstance(tmanData, dict):
                    tankman = Tankman(tmanData[bu'tmanCompDescr'])
                elif isinstance(tmanData, Tankman):
                    tankman = tmanData
                else:
                    tankman = Tankman(tmanData)
                tmanUserStrings.append((bu'{0:s} {1:s} ({2:s}, {3:s})').format(tankman.rankUserName, tankman.lastUserName or tankman.firstUserName, tankman.roleUserName, getUserName(tankman.vehicleNativeDescr.type)))
            except Exception:
                _logger.error(bu'Wrong tankman data: %s', tmanData)
                _logger.exception(bu'getTankmenString catch exception')

        result = bu''
        if dismiss:
            invoiceStr = bu'tankmenInvoiceDismiss'
            tankmanStr = bu'tankmenToRemove'
        else:
            invoiceStr = bu'tankmenInvoiceReceived'
            tankmanStr = bu'tankman'
        if tmanUserStrings:
            result = g_settings.htmlTemplates.format(invoiceStr, ctx={tankmanStr: ((bu', ').join(tmanUserStrings))})
        return result

    @classmethod
    def getGoodiesString(cls, goodies, exclude=None):
        result = []
        boostersStrings = []
        expirableBoostersStrings = []
        boostersDebitedStrings = []
        discountsStrings = []
        equipStrings = []
        equipDebitedStrings = []
        for goodieID, ginfo in iteritems(goodies):
            if exclude is not None and goodieID in exclude:
                continue
            if goodieID in cls._itemsCache.items.shop.boosters:
                booster = cls.__goodiesCache.getBooster(goodieID)
                if booster is not None and booster.enabled:
                    if ginfo.get(bu'count'):
                        if ginfo.get(bu'count') > 0:
                            container = expirableBoostersStrings if booster.isExpirable else boostersStrings
                            container.append(backport.text(R.strings.system_messages.bonuses.booster.value(), name=booster.userName, count=ginfo.get(bu'count')))
                        elif ginfo.get(bu'count') < 0:
                            boostersDebitedStrings.append(backport.text(R.strings.system_messages.bonuses.booster.value(), name=booster.userName, count=abs(ginfo.get(bu'count'))))
                    else:
                        boostersStrings.append(booster.userName)
            elif goodieID in cls._itemsCache.items.shop.discounts:
                discount = cls.__goodiesCache.getDiscount(goodieID)
                if discount is not None and discount.enabled:
                    discountsStrings.append(discount.description)
            elif goodieID in cls._itemsCache.items.shop.demountKits:
                dk = cls.__goodiesCache.getDemountKit(goodieID)
                if dk and dk.enabled:
                    if ginfo.get(bu'count'):
                        if ginfo.get(bu'count') > 0:
                            equipStrings.append(backport.text(R.strings.system_messages.bonuses.booster.value(), name=dk.userName, count=ginfo.get(bu'count')))
                        elif ginfo.get(bu'count') < 0:
                            equipDebitedStrings.append(backport.text(R.strings.system_messages.bonuses.booster.value(), name=dk.userName, count=abs(ginfo.get(bu'count'))))
                    else:
                        equipStrings.append(dk.userName)
            elif goodieID in cls._itemsCache.items.shop.recertificationForms:
                rf = cls.__goodiesCache.getRecertificationForm(goodieID)
                if rf and rf.enabled:
                    if ginfo.get(bu'count'):
                        equipStrings.append(backport.text(R.strings.system_messages.bonuses.booster.value(), name=rf.userName, count=ginfo.get(bu'count')))
                    else:
                        equipStrings.append(rf.userName)
            elif goodieID in cls._itemsCache.items.shop.mentoringLicenses:
                ml = cls.__goodiesCache.getMentoringLicense(goodieID)
                if ml and ml.enabled:
                    if ginfo.get(bu'count'):
                        equipStrings.append(backport.text(R.strings.system_messages.bonuses.booster.value(), name=ml.userName, count=ginfo.get(bu'count')))
                    else:
                        equipStrings.append(ml.userName)

        if boostersStrings:
            result.append(g_settings.htmlTemplates.format(bu'boostersInvoiceReceived', ctx={bu'boosters': ((bu', ').join(boostersStrings))}))
        if expirableBoostersStrings:
            result.append(g_settings.htmlTemplates.format(bu'expirableBoostersInvoiceReceived', ctx={bu'boosters': ((bu', ').join(expirableBoostersStrings))}))
        if boostersDebitedStrings:
            result.append(g_settings.htmlTemplates.format(bu'boostersDebitedInvoiceReceived', ctx={bu'boosters': ((bu', ').join(boostersDebitedStrings))}))
        if discountsStrings:
            result.append(g_settings.htmlTemplates.format(bu'discountsInvoiceReceived', ctx={bu'discounts': ((bu', ').join(discountsStrings))}))
        if equipStrings:
            result.append(g_settings.htmlTemplates.format(bu'equipmentInvoiceReceived', ctx={bu'equipment': ((bu', ').join(equipStrings))}))
        if equipDebitedStrings:
            result.append(g_settings.htmlTemplates.format(bu'equipmentDebitedInvoiceReceived', ctx={bu'equipment': ((bu', ').join(equipDebitedStrings))}))
        return (bu'; ').join(result)

    @classmethod
    def getEnhancementsString(cls, enhancements):
        added = 0
        removed = 0
        result = []
        for extra in itervalues(enhancements):
            count = extra.get(bu'count', 0)
            if count > 0:
                added += count
            else:
                removed += -count

        if added:
            result.append(g_settings.htmlTemplates.format(bu'enhancementsAccruedInvoiceReceived', ctx={bu'count': added}))
        if removed:
            result.append(g_settings.htmlTemplates.format(bu'enhancementsDebitedInvoiceReceived', ctx={bu'count': removed}))
        if not result:
            return None
        else:
            return (bu'; ').join(result)

    @staticmethod
    def getEntitlementsString(entitlements):
        result = [EntitlementBonus.getUserNameWithCount(entitlementID, count) for entitlementID, count in entitlements]
        return (bu', ').join(filter(None, result))

    @staticmethod
    def getRankedBonusBattlesString(persistentBattles, dailyBattles):
        result = []
        rShortCut = R.strings.messenger.serviceChannelMessages.battleResults.quests.rankedBonusBattles
        if persistentBattles > 0:
            count = text_styles.neutral(backport.getIntegralFormat(persistentBattles))
            result.append(backport.text(rShortCut.persistent(), count=count))
        if dailyBattles > 0:
            count = text_styles.neutral(backport.getIntegralFormat(dailyBattles))
            result.append(backport.text(rShortCut.daily(), count=count))
        return (bu', ').join(result)

    def getInvoiceDataAuxMessages(self, data):
        result = []
        result.extend(self.__getDiscardPairModificationsMsg(data))
        return result

    def _composeOperations(self, data):
        dataEx = data.get(bu'data', {})
        if not dataEx:
            return
        operations = []
        self._processCompensations(dataEx)
        for currency, invAsset in iteritems(self.__currencyToInvoiceAsset):
            if currency in dataEx:
                operations.append(self.__getFinOperationString(invAsset, dataEx[currency], formatter=getBWFormatter(currency)))

        freeXp = dataEx.get(bu'freeXP')
        if freeXp is not None:
            operations.append(self.__getFinOperationString(INVOICE_ASSET.FREE_XP, freeXp))
        premium = dataEx.get(PREMIUM_ENTITLEMENTS.BASIC)
        if premium is not None:
            operations.append(self.__getFinOperationString(INVOICE_ASSET.PREMIUM, premium))
        tankPremium = dataEx.get(PREMIUM_ENTITLEMENTS.PLUS)
        if tankPremium is not None:
            operations.append(self.__getTankPremiumString(tankPremium))
        items = dataEx.get(bu'items', {})
        if items:
            operations.append(self.__getItemsString(items))
        tmen = dataEx.get(bu'tankmen', [])
        tmenToRemove = dataEx.get(bu'tmenToRemove', [])
        vehicles = dataEx.get(bu'vehicles', {})
        vehicleItems = {}
        if vehicles:
            if isinstance(vehicles, dict):
                vehicles = [
                 vehicles]
            result = self.getVehiclesString(vehicles)
            if result:
                operations.append(result)
            comptnStr = self.getVehiclesCompensationString(vehicles)
            if comptnStr:
                operations.append(comptnStr)
            for vehicleDict in vehicles:
                for v in itervalues(vehicleDict):
                    tmen.extend(v.get(bu'tankmen', []))
                    items = v.get(bu'items', {})
                    for intCD, count in iteritems(items):
                        if intCD in vehicleItems:
                            vehicleItems[intCD] += count
                        else:
                            vehicleItems[intCD] = count

        if vehicleItems:
            operations.append(self.__getItemsString(vehicleItems, installed=True))
        if tmen:
            operations.append(self.getTankmenString(tmen))
        if tmenToRemove:
            tankmanCache = self._itemsCache.items.getTankmen()
            tmen = [tankmanCache[tankman] for tankman in tmenToRemove.get(bu'ids', [])]
            operations.append(self.getTankmenString(tmen, True))
        blueprints = dataEx.get(bu'blueprints')
        if blueprints:
            operations.append(self.getBlueprintString(blueprints))
        slots = dataEx.get(bu'slots')
        if slots:
            operations.append(self.__getSlotsString(slots))
        berths = dataEx.get(bu'berths')
        if berths:
            operations.append(self.__getBerthsString(berths))
        goodies = dataEx.get(bu'goodies', {})
        if goodies:
            strGoodies = self.getGoodiesString(goodies)
            if strGoodies:
                operations.append(strGoodies)
        enhancements = dataEx.get(bu'enhancements', {})
        if enhancements:
            operations.append(self.getEnhancementsString(enhancements))
        dossier = dataEx.get(bu'dossier', {})
        if dossier:
            operations.append(self.__getDossierString())
        prestigePoints = dataEx.get(bu'prestigePoints', {})
        if prestigePoints:
            operations.extend(self.__getPrestigePointsString(prestigePoints))
        _extendCustomizationData(dataEx, operations, htmlTplPostfix=bu'InvoiceReceived')
        _extendCrewSkinsData(dataEx, operations)
        tankmenFreeXP = dataEx.get(bu'tankmenFreeXP', {})
        if tankmenFreeXP:
            operations.append(self.__getTankmenFreeXPString(tankmenFreeXP))
        tokensStr = self.__getTokensString(dataEx.get(bu'tokens', {}))
        if tokensStr:
            operations.extend(tokensStr)
        entitlementsStr = self.__getEntitlementsString(dataEx.get(bu'entitlements', {}))
        if entitlementsStr:
            operations.append(entitlementsStr)
        lootBoxStr = self.__getLootBoxString(dataEx.get(bu'tokens', {}))
        if lootBoxStr:
            operations.append(lootBoxStr)
        personalExchangeDiscountsList = _processPersonalExchangeRateToken(data=dataEx.get(bu'tokens', {}), itemsCache=self._itemsCache)
        if personalExchangeDiscountsList:
            for rate in personalExchangeDiscountsList:
                exchangeDiscountStr = g_settings.htmlTemplates.format(bu'personalExchangeRateInvoiceReceived', {bu'rate': rate})
                operations.append(exchangeDiscountStr)

        rankedDailyBattles = dataEx.get(bu'rankedDailyBattles', 0)
        rankedPersistentBattles = dataEx.get(bu'rankedBonusBattles', 0)
        rankedBonusBattlesStr = self.__getRankedBonusBattlesString(rankedPersistentBattles, rankedDailyBattles)
        if rankedBonusBattlesStr:
            operations.append(rankedBonusBattlesStr)
        platformCurrenciesStr = self.__getPlatformCurrenciesString(dataEx.get(bu'currencies', {}))
        if platformCurrenciesStr:
            operations.append(platformCurrenciesStr)
        return operations

    def _formatData(self, assetType, data):
        operations = self._composeOperations(data)
        icon = bu'InformationIcon'
        if not operations:
            return None
        else:
            return g_settings.msgTemplates.format(self._getMessageTemplateKey(assetType), ctx={bu'at': (self._getOperationTimeString(data)), 
               bu'desc': (self.__getL10nDescription(data)), 
               bu'op': ((bu'<br/>').join(operations))}, data={bu'icon': icon})

    def _formatAmount(self, assetType, data):
        amount = data.get(bu'amount', None)
        if amount is None:
            return
        else:
            return g_settings.msgTemplates.format(self._getMessageTemplateKey(assetType), ctx={bu'at': (self._getOperationTimeString(data)), 
               bu'desc': (self.__getL10nDescription(data)), 
               bu'op': (self.__getFinOperationString(assetType, amount))})

    def _formatPurchase(self, assetType, data):
        tags = data.get(bu'tags', ())
        if bu'customFormatting' in data.get(bu'tags', ()):
            return None
        else:
            if bu'clansupply.map_product_elite' in tags:
                dataEx = data.get(bu'data', {})
                compensation = data.get(bu'compensation', {})
                dataEx.update(compensation)
            operations = self._composeOperations(data)
            if not operations:
                return None
            ctx = {bu'at': (self._getOperationTimeString(data)), 
               bu'desc': (self.__getL10nDescription(data)), 
               bu'op': ((bu'<br/>').join(operations))}
            templateData = {}
            metadata = data.get(bu'meta')
            title = backport.text(R.strings.messenger.serviceChannelMessages.invoiceReceived.invoice())
            subtitle = bu''
            if metadata:
                purchase = self.__purchaseCache.getCachedPurchase(self.__purchaseCache.getProductCode(metadata))
                titleID = purchase.getTitleID()
                if titleID:
                    title = backport.text(R.strings.messenger.serviceChannelMessages.invoiceReceived.purchase.title.dyn(titleID)())
                else:
                    _logger.info(bu'Could not find title in the purchase descriptor!')
                purchaseName = purchase.getProductName()
                if purchaseName:
                    subtitle = g_settings.htmlTemplates.format(bu'purchaseSubtitle', {bu'text': purchaseName})
                else:
                    _logger.info(bu'Could not find name in the purchase descriptor!')
                iconID = purchase.getIconID()
                if iconID:
                    templateData[bu'icon'] = iconID
                else:
                    _logger.info(bu'Could not find icon in the purchase descriptor!')
            ctx[bu'title'] = title
            ctx[bu'subtitle'] = subtitle
            return g_settings.msgTemplates.format(self._getMessageTemplateKey(assetType), ctx=ctx, data=templateData)

    def _getMessageTemplateKey(self, data):
        return self.__messageTemplateKeys[data]

    @classmethod
    def _getOperationTimeString(cls, data):
        operationTime = data.get(bu'at', None)
        if operationTime:
            fDatetime = TimeFormatter.getLongDatetimeFormat(time_utils.makeLocalServerTime(operationTime))
        else:
            fDatetime = bu'N/A'
        return fDatetime

    @classmethod
    def _getVehicleNames(cls, vehicles):
        addVehNames = []
        removeVehNames = []
        rentedVehNames = []
        for vehicleDict in vehicles:
            for vehCompDescr, vehData in iteritems(vehicleDict):
                if bu'customCompensation' in vehData:
                    continue
                isNegative = False
                if isinstance(vehCompDescr, int):
                    isNegative = vehCompDescr < 0
                isRented = bu'rent' in vehData
                vehicleName = cls.__getVehicleName(vehCompDescr)
                if vehicleName is None:
                    continue
                vehicleInfo = cls.__getVehicleInfo(vehData, isNegative)
                vehicleInfoString = (bu' ({0:s})').format(vehicleInfo) if vehicleInfo else bu''
                vehUserString = (bu'{0:s}{1:s}').format(vehicleName, vehicleInfoString)
                if isNegative:
                    removeVehNames.append(vehUserString)
                elif isRented:
                    rentedVehNames.append(vehUserString)
                else:
                    addVehNames.append(vehUserString)

        return (
         addVehNames, removeVehNames, rentedVehNames)

    @classmethod
    def _getCompensationString(cls, compensationMoney, strItemNames, htmlTplPostfix):
        htmlTemplates = g_settings.htmlTemplates
        values = []
        result = bu''
        currencies = compensationMoney.getSetCurrencies(byWeight=True)
        for currency in currencies:
            key = (bu'{}Compensation').format(currency)
            values.append(htmlTemplates.format(key + htmlTplPostfix, ctx={bu'amount': (applyAll(currency, compensationMoney.get(currency)))}))

        if values:
            result = htmlTemplates.format(bu'compensationFor' + htmlTplPostfix, ctx={bu'items': ((bu', ').join(strItemNames)), 
               bu'compensation': ((bu', ').join(values))})
        return result

    @classmethod
    def _processCompensations(cls, data):

        def __compensationCalc(calc, vehicleDictionary):
            for value in itervalues(vehicleDictionary):
                if bu'rentCompensation' in value:
                    calc += Money.makeFromMoneyTuple(value[bu'rentCompensation'])
                if bu'customCompensation' in value:
                    calc += Money.makeFromMoneyTuple(value[bu'customCompensation'])

            return

        vehicles = data.get(bu'vehicles')
        comp = MONEY_UNDEFINED
        if vehicles is not None:
            if isinstance(vehicles, dict):
                __compensationCalc(comp, vehicles)
            else:
                for vehicle in vehicles:
                    __compensationCalc(comp, vehicle)

        for currency in cls.__currencyToInvoiceAsset:
            if currency in data and comp.isSet(currency):
                data[currency] -= comp.get(currency)
                if data[currency] == 0:
                    del data[currency]

        return

    @classmethod
    def __getBlueprintContext(cls, count):
        return {bu'amount': (backport.getIntegralFormat(abs(count)))}

    @classmethod
    def __formatBlueprintsString(cls, fragmentType, count, ctx):
        if count > 0:
            template = cls.__blueprintsTemplateKeys[fragmentType][0]
        else:
            template = cls.__blueprintsTemplateKeys[fragmentType][1]
        return g_settings.htmlTemplates.format(template, ctx)

    def __prerocessRareAchievements(self, data):
        dossiers = data.get(bu'data', {}).get(bu'dossier', {})
        if dossiers:
            self.__dossierResult = []
            rares = _getRareAchievements(dossiers)
            uniqueAchieves = _composeAchievements(dossiers)
            addDossierStrings, delDossierStrings, addBadgesStrings, removedBadgesStrings = ([], [], [], [])
            for rec in itervalues(uniqueAchieves):
                for (block, name), recData in rec:
                    if name != bu'':
                        isRemoving = recData[bu'value'] < 0
                        if block == BADGES_BLOCK:
                            if isRemoving:
                                removedBadgesStrings.append(backport.text(R.strings.badge.dyn((bu'badge_{}').format(name))()))
                            else:
                                addBadgesStrings.append(backport.text(R.strings.badge.dyn((bu'badge_{}').format(name))()))
                        elif block != ACHIEVEMENT_BLOCK.RARE:
                            achieveStr = _getFormatAchieveString(name, block, recData)
                            if isRemoving:
                                delDossierStrings.append(achieveStr)
                            else:
                                addDossierStrings.append(achieveStr)

            addDossiers = [rare for rare in rares if rare > 0]
            if addDossiers:
                addDossierStrings += _processRareAchievements(addDossiers)
            if addDossierStrings:
                self.__dossierResult.append(g_settings.htmlTemplates.format(bu'dossiersAccruedInvoiceReceived', ctx={bu'dossiers': ((bu', ').join(addDossierStrings))}))
            delDossiers = [abs(rare) for rare in rares if rare < 0]
            if delDossiers:
                delDossierStrings += _processRareAchievements(delDossiers)
            if delDossierStrings:
                self.__dossierResult.append(g_settings.htmlTemplates.format(bu'dossiersDebitedInvoiceReceived', ctx={bu'dossiers': ((bu', ').join(delDossierStrings))}))
            if addBadgesStrings:
                self.__dossierResult.append(g_settings.htmlTemplates.format(bu'badgeAchievement', ctx={bu'badges': ((bu', ').join(addBadgesStrings))}))
            if removedBadgesStrings:
                self.__dossierResult.append(g_settings.htmlTemplates.format(bu'removedBadgeAchievement', ctx={bu'badges': ((bu', ').join(removedBadgesStrings))}))
        return

    def __getDossierString(self):
        return (bu'<br/>').join(self.__dossierResult)

    def __getFinOperationString(self, assetType, amount, formatter=None):
        templateKey = 0 if amount > 0 else 16
        templateKey |= assetType
        ctx = {}
        if formatter is not None:
            ctx[bu'amount'] = formatter(abs(amount))
        else:
            ctx[bu'amount'] = backport.getIntegralFormat(abs(amount))
        return g_settings.htmlTemplates.format(self.__operationTemplateKeys[templateKey], ctx=ctx)

    def __getItemsString(self, items, installed=False):
        accrued = []
        debited = []
        for itemCompactDescr, count in iteritems(items):
            if count:
                try:
                    itemTypeID, _, _ = vehicles_core.parseIntCompactDescr(itemCompactDescr)
                    if itemTypeID == I_T.crewBook:
                        item = tankmen.getItemByCompactDescr(itemCompactDescr)
                        userString = _getCrewBookUserString(item)
                    else:
                        item = vehicles_core.getItemByCompactDescr(itemCompactDescr)
                        userString = item.i18n.userString
                    itemString = (bu'{0:s} "{1:s}" - {2:d} {3:s}').format(getTypeInfoByName(item.itemTypeName)[bu'userString'], userString, abs(count), backport.text(R.strings.messenger.serviceChannelMessages.invoiceReceived.pieces()))
                    if count > 0:
                        accrued.append(itemString)
                    else:
                        debited.append(itemString)
                except Exception:
                    _logger.error(bu'itemCompactDescr can not parse: %s ', itemCompactDescr)
                    _logger.exception(bu'getItemsString catch exception')

        result = bu''
        if accrued:
            if installed:
                templateId = bu'itemsInstalledInvoiceReceived'
            else:
                templateId = bu'itemsAccruedInvoiceReceived'
            result = g_settings.htmlTemplates.format(templateId, ctx={bu'items': ((bu', ').join(accrued))})
        if debited:
            if result:
                result += bu'<br/>'
            result += g_settings.htmlTemplates.format(bu'itemsDebitedInvoiceReceived', ctx={bu'items': ((bu', ').join(debited))})
        return result

    @classmethod
    def __getSlotsString(cls, slots):
        if slots > 0:
            template = bu'slotsAccruedInvoiceReceived'
        else:
            template = bu'slotsDebitedInvoiceReceived'
        return g_settings.htmlTemplates.format(template, {bu'amount': (backport.getIntegralFormat(abs(slots)))})

    @classmethod
    def __getTankPremiumString(cls, expireTime):
        if expireTime > 0:
            template = bu'tankPremiumAccruedInvoiceReceived'
        else:
            template = bu'tankPremiumDebitedInvoiceReceived'
        return g_settings.htmlTemplates.format(template, {bu'amount': (backport.getIntegralFormat(abs(expireTime)))})

    @classmethod
    def __getBerthsString(cls, berths):
        if berths > 0:
            template = bu'berthsAccruedInvoiceReceived'
        else:
            template = bu'berthsDebitedInvoiceReceived'
        return g_settings.htmlTemplates.format(template, {bu'amount': (backport.getIntegralFormat(abs(berths)))})

    @classmethod
    def __getPrestigePointsString(cls, prestigePoints):
        result = []
        operationType = prestigePoints.get(bu'type')
        if operationType not in (u'add', u'set'):
            return result
        else:
            isAddOperation = operationType == bu'add'
            vehicles = prestigePoints.get(bu'vehicles', {})
            for vehIntCD, prestige in iteritems(vehicles):
                vehicle = cls._itemsCache.items.getItemByCD(vehIntCD)
                if vehicle is None:
                    continue
                if isAddOperation:
                    text = backport.text(R.strings.messenger.serviceChannelMessages.invoiceReceived.prestigeAdded(), vehicleName=vehicle.userName, xpCount=text_styles.prestige(prestigePointsToXP(prestige.get(bu'count', 0))))
                elif prestige.get(bu'newPrestigeLevel', 0) < prestige.get(bu'oldPrestigeLevel', 0):
                    return result
                if prestige.get(bu'newPrestigePoints', 0) == 0:
                    text = backport.text(R.strings.messenger.serviceChannelMessages.invoiceReceived.prestigeSet.justLevel(), vehicleName=vehicle.userName, level=text_styles.prestige(prestige.get(bu'newPrestigeLevel', 0)))
                else:
                    text = backport.text(R.strings.messenger.serviceChannelMessages.invoiceReceived.prestigeSet.full(), vehicleName=vehicle.userName, level=text_styles.prestige(prestige.get(bu'newPrestigeLevel', 0)), xpCount=text_styles.prestige(prestigePointsToXP(prestige.get(bu'newPrestigePoints', 0))))
                result.append(g_settings.htmlTemplates.format(bu'vehiclePrestigeInvoiceReceived', {bu'text': text}))

            return result

    @classmethod
    def __getTankmenFreeXPString(cls, data):
        freeXP = set()
        spec = []
        for tankmenDescr, xp in iteritems(data):
            freeXP.add(xp)
            tankman = Tankman(tankmenDescr)
            spec.append((bu'{} {} {}').format(tankman.fullUserName, tankman.roleUserName, getShortUserName(tankman.vehicleNativeDescr.type)))

        specStr = (bu' ({})').format((bu', ').join(spec)) if spec else bu''
        freeXP = freeXP.pop()
        if freeXP > 0:
            template = bu'tankmenFreeXpAccruedInvoiceReceived'
        else:
            template = bu'tankmenFreeXpDebitedInvoiceReceived'
        return g_settings.htmlTemplates.format(template, {bu'tankmenFreeXp': (backport.getIntegralFormat(abs(freeXP))), 
           bu'spec': specStr})

    @classmethod
    def __getL10nDescription(cls, data):
        descr = bu''
        lData = getLocalizedData(data.get(bu'data', {}), bu'localized_description', defVal=None)
        if lData:
            descr = html.escape(lData.get(bu'description', bu''))
            if descr:
                descr = bu'<br/>' + descr
        return descr

    @classmethod
    def __getVehicleInfo(cls, vehData, isWithdrawn):
        vInfo = []
        if isWithdrawn:
            toBarracks = not vehData.get(bu'dismissCrew', False)
            action = backport.text(R.strings.messenger.serviceChannelMessages.invoiceReceived.crewWithdrawn())
            if toBarracks:
                action = backport.text(R.strings.messenger.serviceChannelMessages.invoiceReceived.crewDroppedToBarracks())
            vInfo.append(i18n.makeString(action))
        elif bu'rent' in vehData:
            rentTypeName, rentLeftCount = cls.__processRentVehicleData(vehData[bu'rent'])
            if rentTypeName is not None and rentLeftCount > 0:
                rentLeftStr = backport.text(R.strings.tooltips.quests.awards.vehicleRent.rentLeft.dyn(rentTypeName)(), count=rentLeftCount)
                vInfo.append(rentLeftStr)
        if bu'unlockModules' in vehData:
            vInfo.append(backport.text(R.strings.messenger.serviceChannelMessages.invoiceReceived.unlockedModules()))
        return (bu'; ').join(vInfo)

    @staticmethod
    def __processRentVehicleData(rentData):
        timeLeft = rentData.get(RentDurationKeys.TIME, 0)
        if timeLeft:
            rentInfo = RentalInfoProvider(time=timeLeft)
            timeKey, rentLeftCount = getTimeLeftInfo(rentInfo.getTimeLeft())
            return (
             _RENT_TYPE_NAMES.get(timeKey), rentLeftCount)
        else:
            for rentType in [RentDurationKeys.WINS, RentDurationKeys.BATTLES, RentDurationKeys.DAYS]:
                rentTypeValue = rentData.get(rentType, 0)
                if rentTypeValue > 0 and rentType != float(bu'inf'):
                    return (_RENT_TYPE_NAMES.get(rentType), int(rentTypeValue))

            return (None, 0)

    @classmethod
    def __getVehicleName(cls, vehCompDescr):
        vehicleName = None
        try:
            if vehCompDescr < 0:
                vehCompDescr = abs(vehCompDescr)
            vehicleName = getUserName(vehicles_core.getVehicleType(vehCompDescr))
        except Exception:
            _logger.error(bu'Wrong vehicle compact descriptor: %s', vehCompDescr)
            _logger.exception(bu'getVehicleName catch exception')

        return vehicleName

    def __getTokensString(self, data):
        awardListcount = 0
        tokenStrings = []
        for tokenName, tokenData in iteritems(data):
            count = tokenData.get(bu'count', 0)
            tankmanTokenResult = _processTankmanToken(tokenName)
            if tankmanTokenResult:
                tokenStrings.append(tankmanTokenResult)
            elif tokenName.startswith(BATTLE_BONUS_X5_TOKEN) and count > 0:
                text = backport.text(R.strings.messenger.serviceChannelMessages.battleResults.quests.c_items.name(), name=backport.text(R.strings.quests.bonusName.battle_bonus_x5()), count=backport.getIntegralFormat(count))
                tokenStrings.append(g_settings.htmlTemplates.format(bu'questTokenInvoiceReceived', {bu'text': text}))
            else:
                offerTokenResult = _processOfferToken(tokenName, count)
                if offerTokenResult:
                    tokenStrings.append(offerTokenResult)
            if tokenName == constants.PERSONAL_MISSION_FREE_TOKEN_NAME:
                awardListcount += count
            else:
                quests = self.__eventsCache.getQuestsByTokenRequirement(tokenName)
                for quest in quests:
                    text = quest.getNotificationText().format(count=count)
                    if text:
                        tokenStrings.append(g_settings.htmlTemplates.format(bu'questTokenInvoiceReceived', {bu'text': text}))

        if awardListcount != 0:
            template = bu'awardListAccruedInvoiceReceived' if awardListcount > 0 else bu'awardListDebitedInvoiceReceived'
            tokenStrings.append(g_settings.htmlTemplates.format(template, {bu'count': awardListcount}))
        return tokenStrings

    def __getLootBoxString(self, data):
        boxesList = []
        for tokenName, tokenData in iteritems(data):
            if constants.LOOTBOX_TOKEN_PREFIX in tokenName:
                lootBox = self._itemsCache.items.tokens.getLootBoxByTokenID(tokenName)
                if lootBox is not None:
                    boxesList.append(backport.text(R.strings.lootboxes.notification.lootBoxesAutoOpen.counter(), boxName=lootBox.getUserName(), count=tokenData.get(bu'count', 0)))

        if boxesList:
            return g_settings.htmlTemplates.format(bu'lootBoxesInvoiceReceived', {bu'boxes': ((bu', ').join(boxesList))})
        else:
            return bu''

    def __getEntitlementsString(self, data):
        accrued = []
        debited = []
        for entitlementID, entitlementData in iteritems(data):
            count = entitlementData.get(bu'count', 0)
            accrued.append((entitlementID, max(count, 0)))
            debited.append((entitlementID, max(-count, 0)))

        result = bu''
        accruedStr = self.getEntitlementsString(accrued)
        debitedStr = self.getEntitlementsString(debited)
        if accruedStr:
            templateId = bu'entitlementsAccruedInvoiceReceived'
            result = g_settings.htmlTemplates.format(templateId, ctx={bu'entitlements': accruedStr})
        if debitedStr:
            templateId = bu'entitlementsDebitedInvoiceReceived'
            debitedFormatted = g_settings.htmlTemplates.format(templateId, ctx={bu'entitlements': debitedStr})
            result = text_styles.concatStylesToMultiLine(result, debitedFormatted) if result else debitedFormatted
        return result

    def __getRankedBonusBattlesString(self, persistentBattles, dailyBattles):
        result = bu''
        accruedStr = self.getRankedBonusBattlesString(max(persistentBattles, 0), max(dailyBattles, 0))
        debitedStr = self.getRankedBonusBattlesString(max(-persistentBattles, 0), max(-dailyBattles, 0))
        if accruedStr:
            templateId = bu'rankedBonusBattlesAccruedInvoiceReceived'
            result = g_settings.htmlTemplates.format(templateId, ctx={bu'bonusBattles': accruedStr})
        if debitedStr:
            templateId = bu'rankedBonusBattlesDebitedInvoiceReceived'
            debitedFormatted = g_settings.htmlTemplates.format(templateId, ctx={bu'bonusBattles': debitedStr})
            result = text_styles.concatStylesToMultiLine(result, debitedFormatted) if result else debitedFormatted
        return result

    def __getPlatformCurrenciesString(self, data):
        msgs = []
        for currencyName, countData in iteritems(data):
            count = countData.get(bu'count', 0)
            if count == 0:
                continue
            if count > 0:
                op = bu'received'
            else:
                op = bu'debited'
            msg = backport.text(R.strings.messenger.platformCurrencyMsg.dyn(op).dyn(currencyName)())
            msgs.append(g_settings.htmlTemplates.format(bu'platformCurrency', {bu'msg': msg, 
               bu'count': (backport.getIntegralFormat(abs(count)))}))

        return (bu'<br/>').join(msgs)

    def __getDiscardPairModificationsMsg(self, data):
        dataEx = data.get(bu'data', {})
        result = []
        if not dataEx:
            return result
        else:
            vehicles = dataEx.get(bu'vehicles', [])
            if vehicles:
                if isinstance(vehicles, dict):
                    vehicles = [
                     vehicles]
            for vehicleDict in vehicles:
                for vehCompDescr, vehData in iteritems(vehicleDict):
                    isNegative = False
                    if isinstance(vehCompDescr, int):
                        isNegative = vehCompDescr < 0
                    if bu'customCompensation' not in vehData and isNegative and vehData.get(bu'destroyPairModifications', False):
                        vehicleName = self.__getVehicleName(vehCompDescr)
                        if vehicleName is not None:
                            rMessage = R.strings.messenger.serviceChannelMessages
                            template = self.__DESTROY_PAIR_MODIFICATIONS_MSG_TEMPLATE
                            formatted = g_settings.msgTemplates.format(template, ctx={bu'text': (backport.text(rMessage.vehiclePostProgression.discardAllPairsModification.body(), vehicle=vehicleName))})
                            result.append(MessageData(formatted, self._getGuiSettings(formatted, template)))

            return result

    @adisp_async
    @adisp_process
    def __waitForSyncData(self, data, callback):
        yield lambda callback: callback(True)
        assetType = data.get(bu'assetType', self.__INVALID_TYPE_ASSET)
        if assetType == INVOICE_ASSET.PURCHASE:
            if self.__purchaseCache.canBeRequestedFromProduct(data):
                purchaseDescrUrl = self.__purchaseCache.getProductCode(data.get(bu'meta'))
                pD = yield self.__purchaseCache.requestPurchaseByID(purchaseDescrUrl)
                callback(pD.getDisplayWays().showNotification)
            else:
                _logger.debug(bu'Data can not be requested from the product! System message will be shown without product data!')
                callback(True)
        else:
            callback(True)
        return

    def __getMetaUrlData(self, data):
        meta = data.get(bu'meta')
        if meta:
            productUrl = meta.get(bu'product_id')
            if productUrl:
                return productUrl
            _logger.error(bu'Could not find product_code in meta section of invoice!')
        else:
            _logger.error(bu'Could not find meta section in purchase invoice!')
        return


class AdminMessageFormatter(ServiceChannelFormatter):

    def format(self, message, *args):
        data = decompressSysMessage(message.data)
        if data:
            text = bu''
            if isinstance(data, basestring):
                text = data
            elif isinstance(data, dict):
                text = getLocalizedData({bu'value': data}, bu'value')
            if not text:
                _logger.error(bu'Text of message not found: %s', message)
                return (None, None)
            formatted = g_settings.msgTemplates.format(bu'adminMessage', {bu'text': text})
            return [
             MessageData(formatted, self._getGuiSettings(message, bu'adminMessage'))]
        else:
            return [
             MessageData(None, None)]


class AccountTypeChangedFormatter(ServiceChannelFormatter):

    def format(self, message, *args):
        data = message.data
        isPremium = data.get(bu'isPremium', None)
        expiryTime = data.get(bu'expiryTime', None)
        result = [MessageData(None, None)]
        if isPremium is not None:
            accountTypeName = backport.text(R.strings.menu.accountTypes.base())
            if isPremium:
                accountTypeName = backport.text(R.strings.menu.accountTypes.premium())
            expiryDatetime = TimeFormatter.getLongDatetimeFormat(expiryTime) if expiryTime else None
            if expiryDatetime:
                templateKey = bu'accountTypeChangedWithExpiration'
                ctx = {bu'accType': accountTypeName, 
                   bu'expiryTime': expiryDatetime}
            else:
                templateKey = bu'accountTypeChanged'
                ctx = {bu'accType': accountTypeName}
            formatted = g_settings.msgTemplates.format(templateKey, ctx=ctx)
            result = [MessageData(formatted, self._getGuiSettings(message, templateKey))]
        return result


class _PremiumActionFormatter(ServiceChannelFormatter):
    _templateKey = None
    _msgTemplateKey = None

    def format(self, message, *args):
        data = message.data
        isPremium = data.get(bu'isPremium')
        expiryTime = data.get(bu'expiryTime', 0)
        premiumType = data.get(bu'premType')
        if isPremium is not None and premiumType is not None:
            return [
             MessageData(self._getMessage(isPremium, premiumType, expiryTime), self._getGuiSettings(message, self._templateKey, messageType=message.type))]
        else:
            return [
             MessageData(None, None)]

    def _getMessage(self, isPremium, premiumType, expiryTime):
        return


class PremiumBoughtFormatter(_PremiumActionFormatter):
    _templateKey = str(SYS_MESSAGE_TYPE.premiumBought)
    _msgTemplateKey = str(SYS_MESSAGE_TYPE.premiumChanged)

    def _getMessage(self, isPremium, premiumType, expiryTime):
        result = None
        if isPremium is True and expiryTime > 0:
            formattedText = backport.text(_PREMIUM_MESSAGES[premiumType][self._templateKey], expiryTime=text_styles.titleFont(TimeFormatter.getLongDatetimeFormat(expiryTime)))
            result = g_settings.msgTemplates.format(self._msgTemplateKey, ctx={bu'text': formattedText})
        return result


class PremiumExtendedFormatter(PremiumBoughtFormatter):
    _templateKey = str(SYS_MESSAGE_TYPE.premiumExtended)


class PremiumChangedFormatter(PremiumBoughtFormatter):
    _templateKey = str(SYS_MESSAGE_TYPE.premiumChanged)


class PremiumExpiredFormatter(_PremiumActionFormatter):
    _templateKey = str(SYS_MESSAGE_TYPE.premiumExpired)
    _msgTemplateKey = str(SYS_MESSAGE_TYPE.premiumExpired)

    def _getMessage(self, isPremium, premiumType, expiryTime):
        result = None
        if isPremium is False:
            result = g_settings.msgTemplates.format(self._msgTemplateKey, ctx={bu'text': (backport.text(_PREMIUM_MESSAGES[premiumType][self._templateKey]))})
        return result


class PrebattleFormatter(ServiceChannelFormatter):
    __battleTypeByPrebattleType = {(PREBATTLE_TYPE.TOURNAMENT): bu'tournament', 
       (PREBATTLE_TYPE.CLAN): bu'clan'}
    _battleFinishReasonKeys = {}
    _defaultBattleFinishReasonKey = (
     bu'base', True)

    def isNotify(self):
        return True

    def _getIconId(self, prbType):
        iconId = bu'BattleResultIcon'
        if prbType == PREBATTLE_TYPE.CLAN:
            iconId = bu'ClanBattleResultIcon'
        elif prbType == PREBATTLE_TYPE.TOURNAMENT:
            iconId = bu'TournamentBattleResultIcon'
        return iconId

    def _makeBattleTypeString(self, prbType):
        typeString = self.__battleTypeByPrebattleType.get(prbType, bu'prebattle')
        return backport.text(R.strings.messenger.serviceChannelMessages.prebattle.battleType.dyn(typeString)())

    def _makeDescriptionString(self, data, showBattlesCount=True):
        if bu'localized_data' in data and data[bu'localized_data']:
            description = getPrebattleFullDescription(data, escapeHtml=True)
        else:
            prbType = data.get(bu'type')
            description = self._makeBattleTypeString(prbType)
        battlesLimit = data.get(bu'battlesLimit', 0)
        if showBattlesCount and battlesLimit > 1:
            battlesCount = data.get(bu'battlesCount')
            if battlesCount > 0:
                numberOfBattleString = backport.text(R.strings.messenger.serviceChannelMessages.prebattle.numberOfBattle(), battlesCount)
                description = (bu'{0:s} {1:s}').format(description, numberOfBattleString)
            else:
                _logger.warning(bu'Invalid value of battlesCount: %s', battlesCount)
        return description

    def _getOpponentsString(self, opponents):
        firstOp = opponents.get(bu'1', {}).get(bu'name', bu'')
        secondOp = opponents.get(bu'2', {}).get(bu'name', bu'')
        result = bu''
        if firstOp and secondOp:
            result = g_settings.htmlTemplates.format(bu'prebattleOpponents', ctx={bu'first': (html.escape(firstOp)), 
               bu'second': (html.escape(secondOp))})
        return result

    def _getBattleResultString(self, winner, team):
        result = bu'undefined'
        if 3 > winner > -1 and team in (1, 2):
            if not winner:
                result = bu'draftGame'
            else:
                result = bu'defeat' if team != winner else bu'win'
        return result

    def _makeBattleResultString(self, finishReason, winner, team):
        finishString, showResult = self._battleFinishReasonKeys.get(finishReason, self._defaultBattleFinishReasonKey)
        if showResult:
            resultString = self._getBattleResultString(winner, team)
            resID = R.strings.messenger.serviceChannelMessages.prebattle.finish.dyn(finishString).dyn(resultString)()
        else:
            resID = R.strings.messenger.serviceChannelMessages.prebattle.finish.dyn(finishString)()
        return backport.text(resID)


class PrebattleArenaFinishFormatter(PrebattleFormatter):
    _battleFinishReasonKeys = {(FINISH_REASON.TECHNICAL): (
                                 bu'technical', True), 
       (FINISH_REASON.FAILURE): (
                               bu'failure', False), 
       (FINISH_REASON.UNKNOWN): (
                               bu'failure', False)}

    def format(self, message, *args):
        _logger.debug(bu'prbArenaFinish %s', message)
        data = message.data
        prbType = data.get(bu'type')
        winner = data.get(bu'winner')
        team = data.get(bu'team')
        wins = data.get(bu'wins')
        finishReason = data.get(bu'finishReason')
        if None in [prbType, winner, team, wins, finishReason]:
            return []
        else:
            battleResult = self._makeBattleResultString(finishReason, winner, team)
            subtotal = bu''
            battlesLimit = data.get(bu'battlesLimit', 0)
            if battlesLimit > 1:
                battlesCount = data.get(bu'battlesCount', -1)
                winsLimit = data.get(bu'winsLimit', -1)
                if battlesCount == battlesLimit or winsLimit == wins[1] or winsLimit == wins[2]:
                    playerTeamWins = wins[team]
                    otherTeamWins = wins[2 if team == 1 else 1]
                    if winsLimit > 0 and playerTeamWins < winsLimit and otherTeamWins < winsLimit:
                        winner = None
                    elif playerTeamWins == otherTeamWins:
                        winner = 0
                    else:
                        winner = 1 if wins[1] > wins[2] else 2
                    sessionResult = self._makeBattleResultString(-1, winner, team)
                    subtotal = g_settings.htmlTemplates.format(bu'prebattleTotal', ctx={bu'result': sessionResult, 
                       bu'first': (wins[1]), 
                       bu'second': (wins[2])})
                else:
                    subtotal = g_settings.htmlTemplates.format(bu'prebattleSubtotal', ctx={bu'first': (wins[1]), 
                       bu'second': (wins[2])})
            formatted = g_settings.msgTemplates.format(bu'prebattleArenaFinish', ctx={bu'desc': (self._makeDescriptionString(data)), 
               bu'opponents': (self._getOpponentsString(data.get(bu'opponents', {}))), 
               bu'result': battleResult, 
               bu'subtotal': subtotal}, data={bu'timestamp': (_getTimeStamp(message)), 
               bu'icon': (self._getIconId(prbType))})
            return [
             MessageData(formatted, self._getGuiSettings(message, bu'prebattleArenaFinish'))]


class PrebattleKickFormatter(PrebattleFormatter):

    def format(self, message, *args):
        data = message.data
        result = []
        prbType = data.get(bu'type')
        kickReason = data.get(bu'kickReason')
        if prbType > 0 and kickReason > 0:
            ctx = {}
            kickName = KICK_REASON_NAMES[kickReason]
            resID = R.strings.system_messages.prebattle.kick.reason.dyn(kickName)()
            ctx[bu'reason'] = backport.text(resID)
            if kickReason == KICK_REASON.MODE_DISABLED:
                key = bu'prebattleKickModeDisabled'
            else:
                if prbType in PREBATTLE_TYPE.SQUAD_PREBATTLES:
                    resID = R.strings.system_messages.prebattle.kick.type.squad()
                else:
                    resID = R.strings.system_messages.prebattle.kick.type.unknown()
                ctx[bu'type'] = backport.text(resID)
                key = bu'prebattleKick'
            formatted = g_settings.msgTemplates.format(key, ctx=ctx)
            result = [MessageData(formatted, self._getGuiSettings(message, key))]
        return result


class PrebattleDestructionFormatter(PrebattleFormatter):
    _battleFinishReasonKeys = {(KICK_REASON.ARENA_CREATION_FAILURE): (
                                            bu'failure', False), 
       (KICK_REASON.AVATAR_CREATION_FAILURE): (
                                             bu'failure', False), 
       (KICK_REASON.VEHICLE_CREATION_FAILURE): (
                                              bu'failure', False), 
       (KICK_REASON.PREBATTLE_CREATION_FAILURE): (
                                                bu'failure', False), 
       (KICK_REASON.BASEAPP_CRASH): (
                                   bu'failure', False), 
       (KICK_REASON.CELLAPP_CRASH): (
                                   bu'failure', False), 
       (KICK_REASON.UNKNOWN_FAILURE): (
                                     bu'failure', False), 
       (KICK_REASON.CREATOR_LEFT): (
                                  bu'creatorLeft', False), 
       (KICK_REASON.PLAYERKICK): (
                                bu'playerKick', False), 
       (KICK_REASON.TIMEOUT): (
                             bu'timeout', False)}

    def format(self, message, *args):
        _logger.debug(bu'prbDestruction %s', message)
        data = message.data
        prbType = data.get(bu'type')
        team = data.get(bu'team')
        wins = data.get(bu'wins')
        kickReason = data.get(bu'kickReason')
        if None in [prbType, team, wins, kickReason]:
            return []
        else:
            playerTeamWins = wins[team]
            otherTeamWins = wins[2 if team == 1 else 1]
            winsLimit = data.get(bu'winsLimit')
            if winsLimit > 0 and playerTeamWins < winsLimit and otherTeamWins < winsLimit:
                winner = None
            elif playerTeamWins == otherTeamWins:
                winner = 0
            else:
                winner = 1 if wins[1] > wins[2] else 2
            battleResult = self._makeBattleResultString(kickReason, winner, team)
            total = bu''
            if data.get(bu'battlesLimit', 0) > 1:
                total = (bu'({0:d}:{1:d})').format(wins[1], wins[2])
            formatted = g_settings.msgTemplates.format(bu'prebattleDestruction', ctx={bu'desc': (self._makeDescriptionString(data, showBattlesCount=False)), 
               bu'opponents': (self._getOpponentsString(data.get(bu'opponents', {}))), 
               bu'result': battleResult, 
               bu'total': total}, data={bu'timestamp': (_getTimeStamp(message)), 
               bu'icon': (self._getIconId(prbType))})
            return [
             MessageData(formatted, self._getGuiSettings(message, bu'prebattleDestruction'))]


class VehCamouflageTimedOutFormatter(ServiceChannelFormatter):

    def isNotify(self):
        return True

    def format(self, message, *args):
        data = message.data
        formatted = None
        vehTypeCompDescr = data.get(bu'vehTypeCompDescr')
        if vehTypeCompDescr is not None:
            vType = vehicles_core.getVehicleType(vehTypeCompDescr)
            if vType is not None:
                formatted = g_settings.msgTemplates.format(bu'vehCamouflageTimedOut', ctx={bu'vehicleName': (getUserName(vType))})
        return [
         MessageData(formatted, self._getGuiSettings(message, bu'vehCamouflageTimedOut'))]


class VehEmblemTimedOutFormatter(ServiceChannelFormatter):

    def isNotify(self):
        return True

    def format(self, message, *args):
        data = message.data
        formatted = None
        vehTypeCompDescr = data.get(bu'vehTypeCompDescr')
        if vehTypeCompDescr is not None:
            vType = vehicles_core.getVehicleType(vehTypeCompDescr)
            if vType is not None:
                formatted = g_settings.msgTemplates.format(bu'vehEmblemTimedOut', ctx={bu'vehicleName': (getUserName(vType))})
        return [
         MessageData(formatted, self._getGuiSettings(message, bu'vehEmblemTimedOut'))]


class VehInscriptionTimedOutFormatter(ServiceChannelFormatter):

    def isNotify(self):
        return True

    def format(self, message, *args):
        data = message.data
        formatted = None
        vehTypeCompDescr = data.get(bu'vehTypeCompDescr')
        if vehTypeCompDescr is not None:
            vType = vehicles_core.getVehicleType(vehTypeCompDescr)
            if vType is not None:
                formatted = g_settings.msgTemplates.format(bu'vehInscriptionTimedOut', ctx={bu'vehicleName': (getUserName(vType))})
        return [
         MessageData(formatted, self._getGuiSettings(message, bu'vehInscriptionTimedOut'))]


class ConverterFormatter(ServiceChannelFormatter):
    __itemsCache = dependency.descriptor(IItemsCache)
    __CONVERTER_BLUEPRINTS_TEMPLATE = bu'ConverterBlueprintsNotify'

    def __i18nValue(self, key, isReceived, **kwargs):
        key = (bu'%sReceived' if isReceived else bu'%sWithdrawn') % key
        resID = R.strings.messenger.serviceChannelMessages.sysMsg.converter.dyn(key)()
        return backport.text(resID) % kwargs

    def __vehName(self, vehCompDescr):
        return getUserName(vehicles_core.getVehicleType(abs(vehCompDescr)))

    def format(self, message, *args):
        data = message.data
        text = []
        if data.get(bu'inscriptions'):
            text.append(backport.text(R.strings.messenger.serviceChannelMessages.sysMsg.converter.inscriptions()))
        if data.get(bu'emblems'):
            text.append(backport.text(R.strings.messenger.serviceChannelMessages.sysMsg.converter.emblems()))
        if data.get(bu'camouflages'):
            text.append(backport.text(R.strings.messenger.serviceChannelMessages.sysMsg.converter.camouflages()))
        if data.get(bu'customizations'):
            text.append(backport.text(R.strings.messenger.serviceChannelMessages.sysMsg.converter.customizations()))
        vehicles = data.get(bu'vehicles')
        if vehicles:
            vehiclesReceived = [self.__vehName(cd) for cd in vehicles if cd > 0 and self.__itemsCache.items.doesVehicleExist(cd)]
            if vehiclesReceived:
                text.append(self.__i18nValue(bu'vehicles', True, vehicles=(bu', ').join(vehiclesReceived)))
            vehiclesWithdrawn = [self.__vehName(cd) for cd in vehicles if cd < 0 and self.__itemsCache.items.doesVehicleExist(abs(cd))]
            if vehiclesWithdrawn:
                text.append(self.__i18nValue(bu'vehicles', False, vehicles=(bu', ').join(vehiclesWithdrawn)))
        slots = data.get(bu'slots')
        if slots:
            text.append(self.__i18nValue(bu'slots', slots > 0, slots=backport.getIntegralFormat(abs(slots))))
        for currency in Currency.ALL:
            value = data.get(currency)
            if value:
                formatter = getBWFormatter(currency)
                kwargs = {currency: (formatter(abs(value)))}
                text.append(self.__i18nValue(currency, (value > 0), **kwargs))

        freeXP = data.get(bu'freeXP')
        if freeXP:
            text.append(self.__i18nValue(bu'freeXP', freeXP > 0, freeXP=backport.getIntegralFormat(abs(freeXP))))
        messagesListData = []
        if text:
            formatted = g_settings.msgTemplates.format(bu'ConverterNotify', {bu'text': ((bu'<br/>').join(text))})
            messagesListData.append(MessageData(formatted, self._getGuiSettings(message, bu'ConverterNotify')))
        if data.get(bu'projectionDecalsDemounted'):
            messageKey = R.strings.messenger.serviceChannelMessages.sysMsg.converter.projectionDecalsDemounted()
            messageText = backport.text(messageKey)
            templateName = bu'ProjectionDecalsDemountedSysMessage'
            formatted = g_settings.msgTemplates.format(templateName, {bu'text': messageText})
            messagesListData.append(MessageData(formatted, self._getGuiSettings(message, bu'ProjectionDecalsDemountedSysMessage')))
        blueprints = data.get(bu'blueprints')
        if blueprints:
            blueprintsText = self.__getBlueprintsMessageText(blueprints)
            if blueprintsText is not None:
                messagesListData.append(MessageData(blueprintsText, self._getGuiSettings(message, self.__CONVERTER_BLUEPRINTS_TEMPLATE)))
        postProgressionModified = data.get(bu'modifiedVehicles')
        if postProgressionModified:
            shownCount = 10
            postProgressionStrRoot = R.strings.messenger.serviceChannelMessages.sysMsg.converter.postProgression
            templateName = bu'PostProgressionModifiedSysMessage'
            shownVehicles = [self.__vehName(cd) for cd in list(postProgressionModified)[:shownCount] if cd > 0 and self.__itemsCache.items.doesVehicleExist(cd)]
            additionalVehicles = len(postProgressionModified) - shownCount
            delimiterStr = (bu'
{}').format(backport.text(postProgressionStrRoot.vehiclesList.delimiter()))
            vehiclesListStr = delimiterStr.join(shownVehicles)
            if additionalVehicles > 0:
                additionalStr = backport.text(postProgressionStrRoot.vehiclesList.additionalCount(), vehiclesCount=additionalVehicles)
                vehiclesListStr = delimiterStr.join([vehiclesListStr, additionalStr])
            headerStr = backport.text(postProgressionStrRoot.header())
            messageStr = backport.text(postProgressionStrRoot.description(), vehiclesList=vehiclesListStr)
            messagesListData.append(MessageData(g_settings.msgTemplates.format(templateName, {bu'header': headerStr, 
               bu'text': messageStr}), self._getGuiSettings(message, templateName)))
        return messagesListData

    def __getBlueprintsMessageText(self, blueprints):
        universal = 0
        national = defaultdict(int)
        text = []
        for blueprintCD in blueprints:
            fragmentType = getFragmentType(blueprintCD)
            if fragmentType == BlueprintTypes.INTELLIGENCE_DATA:
                universal += blueprints[blueprintCD]
            elif fragmentType == BlueprintTypes.NATIONAL:
                nationID = getFragmentNationID(blueprintCD)
                nationName = nations.MAP.get(nationID, nations.NONE_INDEX)
                national[nationName] += blueprints[blueprintCD]

        if universal > 0:
            text.append(g_settings.htmlTemplates.format(bu'intelligenceBlueprintReceived', {bu'count': (backport.getIntegralFormat(universal))}))
        for nation in GUI_NATIONS:
            if national[nation] > 0:
                text.append(g_settings.htmlTemplates.format(bu'nationalBlueprintReceived', {bu'count': (backport.getIntegralFormat(national[nation])), 
                   bu'nationName': (backport.text(R.strings.nations.dyn(nation).genetiveCase()))}))

        if text:
            return g_settings.msgTemplates.format(self.__CONVERTER_BLUEPRINTS_TEMPLATE, {bu'text': ((bu'<br/>').join(text))})
        else:
            return


class ClientSysMessageFormatter(ServiceChannelFormatter):
    __templateKey = bu'%sSysMessage'

    def format(self, data, *args):
        if args:
            msgType, _, messageData, savedData = args[0]
        else:
            msgType = bu'Error'
            messageData = None
            savedData = None
        templateKey = self.__templateKey % msgType
        ctx = {bu'text': data}
        if messageData:
            ctx.update(messageData)
        formatted = g_settings.msgTemplates.format(templateKey, ctx=ctx, data={bu'savedData': savedData})
        return [
         MessageData(formatted, self._getGuiSettings(args, templateKey))]

    def _getGuiSettings(self, data, key=None, priorityLevel=None, groupID=None):
        if isinstance(data, tuple) and data:
            auxData = data[0][:]
            if len(data[0]) > 1 and priorityLevel is None:
                priorityLevel = data[0][1]
        else:
            auxData = []
        if priorityLevel is None:
            priorityLevel = g_settings.msgTemplates.priority(key)
        if groupID is None:
            groupID = g_settings.msgTemplates.groupID(key)
        lifeTime = g_settings.msgTemplates.lifeTime(key)
        return NotificationGuiSettings(self.isNotify(), priorityLevel=priorityLevel, auxData=auxData, groupID=groupID, lifeTime=lifeTime)


class PremiumAccountExpiryFormatter(ClientSysMessageFormatter):

    def format(self, data, *args):
        formatted = g_settings.msgTemplates.format(bu'durationOfPremiumAccountExpires', ctx={bu'expiryTime': (text_styles.titleFont(TimeFormatter.getLongDatetimeFormat(data)))})
        return [
         MessageData(formatted, self._getGuiSettings(args, bu'durationOfPremiumAccountExpires'))]


class SessionControlFormatter(ServiceChannelFormatter):

    def _doFormat(self, text, key, auxData):
        formatted = g_settings.msgTemplates.format(key, {bu'text': text})
        priorityLevel = g_settings.msgTemplates.priority(key)
        return [
         MessageData(formatted, NotificationGuiSettings(self.isNotify(), priorityLevel=priorityLevel, auxData=auxData))]


class AOGASNotifyFormatter(SessionControlFormatter):

    def format(self, data, *args):
        return self._doFormat(backport.text(R.strings.aogas.dyn(data.name())()), bu'AOGASNotify', *args)


class KoreaParentalControlFormatter(SessionControlFormatter):

    def format(self, data, *args):
        return self._doFormat(data, (bu'%sSysMessage' % SM_TYPE.Warning), *args)


class VehicleTypeLockExpired(ServiceChannelFormatter):

    def format(self, message, *args):
        result = []
        if message.data:
            ctx = {}
            vehTypeCompDescr = message.data.get(bu'vehTypeCompDescr')
            if vehTypeCompDescr is None:
                templateKey = bu'vehiclesAllLockExpired'
            else:
                templateKey = bu'vehicleLockExpired'
                ctx[bu'vehicleName'] = getUserName(vehicles_core.getVehicleType(vehTypeCompDescr))
            formatted = g_settings.msgTemplates.format(templateKey, ctx=ctx)
            result = [MessageData(formatted, self._getGuiSettings(message, bu'vehicleLockExpired'))]
        return result


class ServerDowntimeCompensation(ServiceChannelFormatter):
    __templateKey = bu'serverDowntimeCompensation'

    def format(self, message, *args):
        result = []
        subjects = bu''
        data = message.data
        if data is not None:
            for key, value in data.items():
                if value:
                    if subjects:
                        subjects += bu', '
                    subjects += backport.text(R.strings.messenger.serviceChannelMessages.serverDowntimeCompensation.dyn(key)())

            if subjects:
                formatted = g_settings.msgTemplates.format(self.__templateKey, ctx={bu'text': (backport.text(R.strings.messenger.serviceChannelMessages.serverDowntimeCompensation.message()) % subjects)})
                result = [
                 MessageData(formatted, self._getGuiSettings(message, self.__templateKey))]
        return result


class ActionNotificationFormatter(ClientSysMessageFormatter):
    __templateKey = bu'action%s'

    def format(self, message, *args):
        result = []
        data = message.get(bu'data')
        if data:
            templateKey = self.__templateKey % message.get(bu'state', bu'')
            formatted = g_settings.msgTemplates.format(templateKey, ctx={bu'text': data}, data={bu'icon': (message.get(bu'type', bu''))})
            result = [
             MessageData(formatted, self._getGuiSettings(args, templateKey))]
        return result


class QuestAchievesFormatter(object):
    _SEPARATOR = bu'<br/>'
    __lobbyContext = dependency.descriptor(ILobbyContext)
    __goodiesCache = dependency.descriptor(IGoodiesCache)
    __lootboxSystem = dependency.descriptor(ILootBoxSystemController)
    _itemsCache = dependency.descriptor(IItemsCache)
    _c11nService = dependency.descriptor(ICustomizationService)

    @classmethod
    def formatQuestAchieves(cls, data, asBattleFormatter, processCustomizations=True, processTokens=True):
        result = cls.getFormattedAchieves(data, asBattleFormatter, processCustomizations, processTokens)
        if result:
            return cls._SEPARATOR.join(result)
        else:
            return

    @classmethod
    def getFormattedAchieves(cls, data, asBattleFormatter, processCustomizations=True, processTokens=True):
        result = []
        if processTokens:
            tokenResult = cls._processTokens(data)
            if tokenResult:
                result.append(tokenResult)
        if not asBattleFormatter:
            crystal = data.get(Currency.CRYSTAL, 0)
            if crystal:
                fomatter = getBWFormatter(Currency.CRYSTAL)
                result.append(cls.__makeQuestsAchieve(bu'battleQuestsCrystal', crystal=fomatter(crystal)))
            eventCoin = data.get(Currency.EVENT_COIN, 0)
            if eventCoin:
                fomatter = getBWFormatter(Currency.EVENT_COIN)
                result.append(cls.__makeQuestsAchieve(bu'battleQuestsEventCoin', eventCoin=fomatter(eventCoin)))
            equipCoin = data.get(Currency.EQUIP_COIN, 0)
            if equipCoin:
                fomatter = getBWFormatter(Currency.EQUIP_COIN)
                result.append(cls.__makeQuestsAchieve(bu'battleQuestsEquipCoin', equipCoin=fomatter(equipCoin)))
            gold = data.get(Currency.GOLD, 0)
            if gold:
                fomatter = getBWFormatter(Currency.GOLD)
                result.append(cls.__makeQuestsAchieve(bu'battleQuestsGold', gold=fomatter(gold)))
            bpcoin = data.get(Currency.BPCOIN, 0)
            if bpcoin:
                fomatter = getBWFormatter(Currency.BPCOIN)
                result.append(cls.__makeQuestsAchieve(bu'battleQuestsBpcoin', bpcoin=fomatter(bpcoin)))
            platformCurrencies = data.get(bu'currencies', {})
            for currency, countDict in iteritems(platformCurrencies):
                result.append(cls.__makeQuestsAchieve(bu'platformCurrency', msg=backport.text(R.strings.messenger.platformCurrencyMsg.received.dyn(currency)()), count=backport.getIntegralFormat(countDict.get(bu'count', 0))))

        for premiumType in PREMIUM_ENTITLEMENTS.ALL_TYPES:
            premium = data.get(premiumType, 0)
            if premium:
                result.append(cls.__makeQuestsAchieve(_PREMIUM_TEMPLATES[premiumType], days=premium))

        if not asBattleFormatter:
            freeXP = data.get(bu'freeXP', 0)
            if freeXP:
                result.append(cls.__makeQuestsAchieve(bu'battleQuestsFreeXP', freeXP=backport.getIntegralFormat(freeXP)))
        vehiclesList = data.get(bu'vehicles', [])
        msg = InvoiceReceivedFormatter.getVehiclesString(vehiclesList, htmlTplPostfix=bu'QuestsReceived')
        if msg:
            result.append(msg)
        comptnStr = InvoiceReceivedFormatter.getVehiclesCompensationString(vehiclesList, htmlTplPostfix=bu'QuestsReceived')
        if comptnStr:
            result.append(cls._SEPARATOR + comptnStr if result else comptnStr)
        if not asBattleFormatter:
            creditsVal = data.get(Currency.CREDITS, 0)
            if creditsVal:
                fomatter = getBWFormatter(Currency.CREDITS)
                result.append(cls.__makeQuestsAchieve(bu'battleQuestsCredits', credits=fomatter(creditsVal)))
        slots = data.get(bu'slots', 0)
        if slots:
            result.append(cls.__makeQuestsAchieve(bu'battleQuestsSlots', slots=backport.getIntegralFormat(slots)))
        if not asBattleFormatter:
            dailyBattles = data.get(bu'rankedDailyBattles', 0)
            persistBattles = data.get(bu'rankedBonusBattles', 0)
            rankedBonusBattlesStr = InvoiceReceivedFormatter.getRankedBonusBattlesString(persistBattles, dailyBattles)
            if rankedBonusBattlesStr:
                mainStrRes = R.strings.messenger.serviceChannelMessages.battleResults.quests.rankedBonusBattles()
                result.append(backport.text(mainStrRes, bonusBattles=rankedBonusBattlesStr))
        items = data.get(bu'items', {})
        itemsNames = []
        for intCD, count in iteritems(items):
            itemTypeID, _, _ = vehicles_core.parseIntCompactDescr(intCD)
            if itemTypeID == I_T.crewBook:
                if asBattleFormatter:
                    continue
                itemDescr = tankmen.getItemByCompactDescr(intCD)
                name = _getCrewBookUserString(itemDescr)
            else:
                itemDescr = vehicles_core.getItemByCompactDescr(intCD)
                name = itemDescr.i18n.userString
            itemsNames.append(backport.text(R.strings.messenger.serviceChannelMessages.battleResults.quests.c_items.name(), name=name, count=backport.getIntegralFormat(count)))

        goodies = data.get(bu'goodies', {})
        excludeGoodies = set()
        for goodieID, ginfo in iteritems(goodies):
            if goodieID in cls._itemsCache.items.shop.demountKits:
                excludeGoodies.add(goodieID)
                demountKit = cls.__goodiesCache.getDemountKit(goodieID)
                if demountKit is not None and demountKit.enabled:
                    itemsNames.append(backport.text(R.strings.demount_kit.demountKit.gained.count(), count=ginfo.get(bu'count')))
            elif goodieID in cls._itemsCache.items.shop.recertificationForms:
                excludeGoodies.add(goodieID)
                rf = cls.__goodiesCache.getRecertificationForm(goodieID)
                if rf is not None and rf.enabled:
                    itemsNames.append(backport.text(R.strings.system_messages.bonuses.booster.value(), count=ginfo.get(bu'count'), name=rf.userName))
            elif goodieID in cls._itemsCache.items.shop.mentoringLicenses:
                excludeGoodies.add(goodieID)
                mentoringLicense = cls.__goodiesCache.getMentoringLicense(goodieID)
                if mentoringLicense is not None and mentoringLicense.enabled:
                    itemsNames.append(backport.text(R.strings.system_messages.bonuses.booster.value(), count=ginfo.get(bu'count'), name=mentoringLicense.userName))

        abilityPts = data.get(constants.EPIC_ABILITY_PTS_NAME)
        if abilityPts:
            name = backport.text(R.strings.messenger.serviceChannelMessages.battleResults.epicAbilityPoints())
            itemsNames.append(backport.text(R.strings.messenger.serviceChannelMessages.battleResults.quests.c_items.name(), name=name, count=backport.getIntegralFormat(abilityPts)))
        tokens = data.get(bu'tokens')
        personalExchangeDiscountsInfo = []
        if tokens:
            for tokenID, tokenData in iteritems(tokens):
                count = tokenData.get(bu'count', 0)
                if count <= 0:
                    continue
                count = backport.getIntegralFormat(count)
                if tokenID.startswith(BATTLE_BONUS_X5_TOKEN):
                    itemsNames.append(backport.text(R.strings.messenger.serviceChannelMessages.battleResults.quests.c_items.name(), name=backport.text(R.strings.quests.bonusName.battle_bonus_x5()), count=count))
                elif tokenID.startswith(CREW_BONUS_X3_TOKEN):
                    itemsNames.append(backport.text(R.strings.messenger.serviceChannelMessages.battleResults.quests.c_items.name(), name=backport.text(R.strings.quests.bonusName.crew_bonus_x3()), count=count))
                elif tokenID.startswith(EXCHANGE_RATE_GOLD_NAME) or tokenID.startswith(EXCHANGE_RATE_FREE_XP_NAME):
                    personalExchangeDiscountsInfo.extend(_processPersonalExchangeRateToken(data={tokenID: tokenData}, itemsCache=cls._itemsCache))
                elif tokenID.startswith(constants.LOOTBOX_TOKEN_PREFIX):
                    lootboxStr = cls._processLootBoxToken(tokenID, count)
                    if lootboxStr:
                        itemsNames.append(lootboxStr)
                elif isPMPoints(tokenID):
                    itemsNames.insert(0, backport.text(R.strings.messenger.serviceChannelMessages.battleResults.quests.personal_missions_points(), count=count))
                elif tokenID.startswith(constants.CUSTOMIZATION_PROGRESS_PREFIX):
                    styleID = int(tokenID.split(bu'_')[2])
                    style = cls._c11nService.getItemByID(GUI_ITEM_TYPE.STYLE, styleID)
                    itemsNames.append(backport.text(R.strings.messenger.serviceChannelMessages.battleResults.quests.c_items.name(), name=style.userName, count=count))

        entitlementsList = [(eID, eData.get(bu'count', 0)) for eID, eData in iteritems(data.get(bu'entitlements', {}))]
        entitlementsStr = InvoiceReceivedFormatter.getEntitlementsString(entitlementsList)
        if entitlementsStr:
            itemsNames.append(entitlementsStr)
        if itemsNames:
            result.append(cls.__makeQuestsAchieve(bu'battleQuestsItems', names=(bu', ').join(itemsNames)))
        _extendCrewSkinsData(data, result)
        if processCustomizations:
            _extendCustomizationData(data, result, htmlTplPostfix=bu'QuestsReceived')
        berths = data.get(bu'berths', 0)
        if berths:
            result.append(cls.__makeQuestsAchieve(bu'battleQuestsBerths', berths=backport.getIntegralFormat(berths)))
        tmen = data.get(bu'tankmen', {})
        if tmen:
            result.append(InvoiceReceivedFormatter.getTankmenString(tmen))
        goodies = data.get(bu'goodies', {})
        if goodies:
            strGoodies = InvoiceReceivedFormatter.getGoodiesString(goodies, exclude=excludeGoodies)
            if strGoodies:
                result.append(strGoodies)
        enhancements = data.get(bu'enhancements', {})
        if enhancements:
            strEnhancements = InvoiceReceivedFormatter.getEnhancementsString(enhancements)
            if strEnhancements:
                result.append(strEnhancements)
        if not asBattleFormatter:
            blueprints = data.get(bu'blueprints', {})
            if blueprints:
                strBlueprints = InvoiceReceivedFormatter.getBlueprintString(blueprints)
                if strBlueprints:
                    result.append(strBlueprints)
        if not asBattleFormatter:
            achievementsNames = cls._extractAchievements(data)
            if achievementsNames:
                result.append(cls.__makeQuestsAchieve(bu'battleQuestsPopUps', achievements=(bu', ').join(achievementsNames)))
            addBadgesStrings, removedBadgesStrings = cls.__extractBadges(data)
            if addBadgesStrings:
                result.append(cls.__makeQuestsAchieve(bu'badgeAchievement', badges=(bu', ').join(addBadgesStrings)))
            if removedBadgesStrings:
                result.append(cls.__makeQuestsAchieve(bu'removedBadgeAchievement', badges=(bu', ').join(removedBadgesStrings)))
        if not asBattleFormatter:
            for crewbookName in data.get(bu'selectableCrewbook', {}):
                result.append(backport.text(R.strings.messenger.serviceChannelMessages.selectableCrewbook.dyn(crewbookName)()))

        if not asBattleFormatter:
            strDogTags = cls._processDogTags(data.get(bu'dogTagComponents', {}))
            if strDogTags:
                result.append(strDogTags)
        if personalExchangeDiscountsInfo:
            for rate in personalExchangeDiscountsInfo:
                exchangeDiscountStr = g_settings.htmlTemplates.format(bu'personalExchangeRateReceived', {bu'rate': rate})
                result.append(exchangeDiscountStr)

        petNames = cls.__extractPets(data)
        if petNames:
            result.append(cls.__makeQuestsAchieve(bu'battleQuestsPets', pets=(bu', ').join(petNames)))
        return result

    @classmethod
    def _processTokens(cls, data):
        return bu''

    @classmethod
    def _processLootBoxToken(cls, tokenID, count):
        lootBox = cls._itemsCache.items.tokens.getLootBoxByTokenID(tokenID)
        if lootBox is not None and lootBox.getType() in cls.__lootboxSystem.getActiveEvents():
            return backport.text(R.strings.messenger.serviceChannelMessages.battleResults.quests.c_items.name(), name=lootBox.getUserName(), count=count)
        else:
            return bu''

    @classmethod
    def _processDogTags(cls, dogTags):
        result = []
        for dogTag in dogTags:
            componentID = dogTag.get(bu'id')
            component = componentConfigAdapter.getComponentById(componentID)
            if component is None:
                _logger.error(bu'Wrong DogTag componentID: %s', componentID)
                continue
            result.append(backport.text(R.strings.messenger.serviceChannelMessages.dogTags.bonus.dyn(component.viewType.value)(), name=dogTagComposer.getComponentTitle(componentID)))

        return cls._SEPARATOR.join(result)

    @classmethod
    def _extractAchievements(cls, data):
        achieves = data.get(bu'popUpRecords', [])
        result = set()
        for recordIdx, value in achieves:
            record = DB_ID_TO_RECORD[recordIdx]
            if record[0] == BADGES_BLOCK:
                continue
            factory = getAchievementFactory(record)
            if factory is not None:
                a = factory.create(value=int(value))
                if a is not None:
                    result.add(a.getUserName())

        return result

    @staticmethod
    def __extractBadges(data):
        addBadgesStrings, removedBadgesStrings = [], []
        for rec in data.get(bu'dossier', {}).values():
            it = rec if not isinstance(rec, dict) else iteritems(rec)
            for (block, name), recData in it:
                if name != bu'':
                    isRemoving = recData[bu'value'] < 0
                    if block == BADGES_BLOCK:
                        if isRemoving:
                            removedBadgesStrings.append(backport.text(R.strings.badge.dyn((bu'badge_{}').format(name))()))
                        else:
                            addBadgesStrings.append(backport.text(R.strings.badge.dyn((bu'badge_{}').format(name))()))

        return (
         addBadgesStrings, removedBadgesStrings)

    @staticmethod
    def __extractPets(data):
        result = []
        pets = data.get(bu'pets')
        if pets:
            from gui.pet_system.pet_item_helper import PetItem
            petMsg = R.strings.pet_system
            result = [backport.text(petMsg.breedName.dyn(PetItem.getPetBreed(petID))()) for petID in pets]
        return result

    @classmethod
    def __makeQuestsAchieve(cls, key, **kwargs):
        return g_settings.htmlTemplates.format(key, kwargs)


class TokenQuestsFormatter(WaitItemsSyncFormatter):
    __eventsCache = dependency.descriptor(IEventsCache)
    __MESSAGE_TEMPLATE = bu'tokenQuests'

    def __init__(self, subFormatters=()):
        super(TokenQuestsFormatter, self).__init__()
        self._achievesFormatter = QuestAchievesFormatter()
        self.__subFormatters = subFormatters
        return

    @adisp_async
    @adisp_process
    def format(self, message, callback):
        isSynced = yield self._waitForSyncItems()
        messageDataList = []
        if isSynced:
            data = message.data or {}
            completedQuestIDs = set(data.get(bu'completedQuestIDs', set()))
            completedQuestIDs.update(data.get(bu'rewardsGottenQuestIDs', set()))
            popUps = set(data.get(bu'popUpRecords', set()))
            for qID in completedQuestIDs:
                self.__processMetaActions(qID)

            for subFormatter in self.__collectSubFormatters():
                subTokenQuestIDs = subFormatter.getQuestOfThisGroup(completedQuestIDs)
                if subTokenQuestIDs:
                    if subFormatter.isAsync():
                        result = yield subFormatter.format(message)
                    else:
                        result = subFormatter.format(message)
                    if result:
                        messageDataList.extend(result)
                    completedQuestIDs.difference_update(subTokenQuestIDs)
                    popUps.difference_update(subFormatter.getPopUps(message))

            if completedQuestIDs or popUps:
                messageData = self.__formatSimpleTokenQuests(message, completedQuestIDs, popUps)
                if messageData is not None:
                    messageDataList.append(messageData)
        if messageDataList:
            callback(messageDataList)
            return
        else:
            callback([MessageData(None, None)])
            return

    def canBeEmpty(self):
        return True

    @classmethod
    def __processMetaActions(cls, questID):
        quest = cls.__eventsCache.getAllQuests().get(questID)
        if quest is None:
            _logger.debug(bu'Could not find quest with ID: %s', questID)
            return
        else:
            for bonus in quest.getBonuses():
                if not isinstance(bonus, MetaBonus):
                    continue
                for action, params in bonus.getActions():
                    bonus.handleAction(action, params)

            return

    def __collectSubFormatters(self):
        self.__subFormatters = self.__subFormatters or collectTokenQuestsSubFormatters()
        return self.__subFormatters

    def __formatSimpleTokenQuests(self, message, questIDs, popUps):
        rewards = getRewardsForQuests(message, questIDs)
        rewards[bu'popUpRecords'] = popUps
        fmt = self._achievesFormatter.formatQuestAchieves(rewards, asBattleFormatter=False, processCustomizations=True)
        if fmt is not None:
            templateParams = {bu'achieves': fmt}
            settings = self._getGuiSettings(message, self.__MESSAGE_TEMPLATE)
            formatted = g_settings.msgTemplates.format(self.__MESSAGE_TEMPLATE, templateParams)
            return MessageData(formatted, settings)
        else:
            return


class NCMessageFormatter(ServiceChannelFormatter):
    __templateKeyFormat = bu'notificationsCenterMessage_{0}'

    def format(self, message, *args):
        _logger.debug(bu'Message has received from notification center %s', message)
        data = z_loads(message.data)
        if not data:
            return []
        if bu'body' not in data or not data[bu'body']:
            return []
        templateKey = self.__getTemplateKey(data)
        priority = self.__getGuiPriority(data)
        topic = self.__getTopic(data)
        body = self.__getBody(data)
        settings = self._getGuiSettings(message, templateKey, priority)
        msgType = data[bu'type']
        if msgType == NC_MESSAGE_TYPE.POLL:
            if not GUI_SETTINGS.isPollEnabled:
                return []
            if not self.__fetchPollData(data, settings):
                return []
        formatted = g_settings.msgTemplates.format(templateKey, ctx={bu'topic': topic, bu'body': body})
        return [
         MessageData(formatted, settings)]

    def __getTemplateKey(self, data):
        if bu'type' in data:
            msgType = data[bu'type']
            if msgType not in NC_MESSAGE_TYPE.RANGE:
                _logger.warning(bu'Type of message is not valid, uses default type %s', msgType)
                msgType = NC_MESSAGE_TYPE.INFO
        else:
            msgType = NC_MESSAGE_TYPE.INFO
        return self.__templateKeyFormat.format(msgType)

    def __getGuiPriority(self, data):
        priority = NC_MESSAGE_PRIORITY.DEFAULT
        if bu'priority' in data:
            priority = data[bu'priority']
            if priority not in NC_MESSAGE_PRIORITY.ORDER:
                _logger.warning(bu'Priority of message is not valid, uses default priority %s', priority)
                priority = NC_MESSAGE_PRIORITY.DEFAULT
        return NotificationPriorityLevel.convertFromNC(priority)

    def __getTopic(self, data):
        topic = bu''
        if bu'topic' in data:
            topic = data[bu'topic']
        if topic:
            topic = g_settings.htmlTemplates.format(bu'notificationsCenterTopic', ctx={bu'topic': topic})
        return topic

    def __getBody(self, data):
        body = data[bu'body']
        if bu'context' in data:
            body = body % self.__formatContext(data[bu'context'])
        return body

    def __fetchPollData(self, data, settings):
        result = False
        if bu'link' in data and data[bu'link']:
            if bu'topic' in data:
                topic = data[bu'topic']
            else:
                topic = bu''
            settings.auxData = [data[bu'link'], topic]
            result = True
        return result

    def __formatContext(self, ctx):
        result = {}
        if not isinstance(ctx, dict):
            _logger.error(bu'Context is invalid %s', ctx)
            return result
        getItemFormat = NCContextItemFormatter.getItemFormat
        for key, item in iteritems(ctx):
            if len(item) > 1:
                itemType, itemValue = item[0:2]
                result[key] = getItemFormat(itemType, itemValue)
            else:
                _logger.error(bu'Context item is invalid %s', item)
                result[key] = str(item)

        return result


class ClanMessageFormatter(ServiceChannelFormatter):
    __templates = {(SYS_MESSAGE_CLAN_EVENT.LEFT_CLAN): bu'clanMessageWarning'}

    def format(self, message, *args):
        _logger.debug(bu'Message has received from clan %s', message)
        data = message.data
        if data and bu'event' in data:
            event = data[bu'event']
            templateKey = self.__templates.get(event)
            fullName = getClanFullName(passCensor(data[bu'clanName']), passCensor(data[bu'clanAbbrev']))
            message = backport.text(R.strings.messenger.serviceChannelMessages.clan.dyn(SYS_MESSAGE_CLAN_EVENT_NAMES[event])())
            formatted = g_settings.msgTemplates.format(templateKey, ctx={bu'message': message, bu'fullClanName': fullName})
            settings = self._getGuiSettings(message, templateKey)
            return [
             MessageData(formatted, settings)]
        return []


class StrongholdMessageFormatter(ServiceChannelFormatter):
    __templates = {(constants.SYS_MESSAGE_FORT_EVENT.RESERVE_ACTIVATED): bu'fortReserveActivatedMessage'}
    DEFAULT_WARNING = bu'fortMessageWarning'

    def __init__(self):
        super(StrongholdMessageFormatter, self).__init__()
        self.__messagesFormatters = {(constants.SYS_MESSAGE_FORT_EVENT.RESERVE_ACTIVATED): (BoundMethodWeakref(self._reserveActivatedMessage)), 
           (constants.SYS_MESSAGE_FORT_EVENT.RESERVE_EXPIRED): (BoundMethodWeakref(self._reserveExpiredMessage))}
        return

    def format(self, message, *args):
        _logger.debug(bu'Message has received from fort %s', message)
        data = message.data
        if data and bu'event' in data:
            event = data[bu'event']
            templateKey = self.__templates.get(event, self.DEFAULT_WARNING)
            formatter = self.__messagesFormatters.get(event)
            if formatter is not None:
                messageSting = formatter(data)
                formatted = g_settings.msgTemplates.format(templateKey, ctx={bu'message': messageSting})
                settings = self._getGuiSettings(message, templateKey)
                return [
                 MessageData(formatted, settings)]
            _logger.warning(bu'StrongholdMessageFormatter has no available formatters for given message type: %s', event)
        return []

    def _buildMessage(self, event, ctx=None):
        if ctx is None:
            ctx = {}
        return backport.text(R.strings.messenger.serviceChannelMessages.fort.dyn(SYS_MESSAGE_FORT_EVENT_NAMES[event])(), **ctx)

    def getOrderUserString(self, orderTypeID):
        return backport.text(R.strings.fortifications.orders.dyn(constants.FORT_ORDER_TYPE_NAMES[orderTypeID])())

    def _reserveActivatedMessage(self, data):
        event = data[bu'event']
        orderTypeID = data[bu'orderTypeID']
        expirationTime = data[bu'timeExpiration']
        order = text_styles.neutral(self.getOrderUserString(orderTypeID))
        return self._buildMessage(event, {bu'order': order, 
           bu'timeLeft': (backport.getTillTimeStringByRClass(time_utils.getTimeDeltaFromNow(expirationTime), R.strings.menu.Time.timeValueWithSecs, removeLeadingZeros=False))})

    def _reserveExpiredMessage(self, data):
        return self._buildMessage(data[bu'event'], {bu'order': (self.getOrderUserString(data[bu'orderTypeID']))})


class VehicleRentedFormatter(ServiceChannelFormatter):
    _templateKey = bu'vehicleRented'

    def format(self, message, *args):
        data = message.data
        vehTypeCD = data.get(bu'vehTypeCD', None)
        expiryTime = data.get(bu'time', None)
        if vehTypeCD is not None:
            return [
             MessageData(self._getMessage(vehTypeCD, expiryTime), self._getGuiSettings(message, self._templateKey))]
        else:
            return []

    def _getMessage(self, vehTypeCD, expiryTime):
        vehicleName = getUserName(vehicles_core.getVehicleType(vehTypeCD))
        ctx = {bu'vehicleName': vehicleName, 
           bu'expiryTime': (text_styles.titleFont(TimeFormatter.getLongDatetimeFormat(expiryTime)))}
        return g_settings.msgTemplates.format(self._templateKey, ctx=ctx)


class RentalsExpiredFormatter(ServiceChannelFormatter):
    _templateKey = bu'rentalsExpired'

    def format(self, message, *args):
        vehTypeCD = message.data.get(bu'vehTypeCD', None)
        if vehTypeCD is not None:
            return [
             MessageData(self._getMessage(vehTypeCD), self._getGuiSettings(message, self._templateKey))]
        else:
            return (None, None)

    def _getMessage(self, vehTypeCD):
        vehicleName = getUserName(vehicles_core.getVehicleType(vehTypeCD))
        ctx = {bu'vehicleName': vehicleName}
        return g_settings.msgTemplates.format(self._templateKey, ctx=ctx)


class PersonalMissionsQuestAchievesFormatter(QuestAchievesFormatter):
    __eventsCache = dependency.descriptor(IEventsCache)

    @classmethod
    def _processTokens(cls, data):
        questID = data.get(bu'potapovQuestID')
        tokens = data.get(bu'tokens', {})
        quest = cls.__eventsCache.getPersonalMissions().getAllQuests().get(questID)
        if quest:
            result = []
            completionToken = PERSONAL_MISSION_TOKEN % (quest.getCampaignID(), quest.getOperationID())
            if completionToken in tokens:
                bonuses = quest.getBonuses(bu'tokens')
                if bonuses:
                    for b in bonuses:
                        if b.getName() == bu'completionTokens' and completionToken in b.getTokens().keys():
                            tUserName = first(CompletionTokensBonusFormatter().format(b)).userName
                            result.append(g_settings.htmlTemplates.format(bu'completionTokens', {bu'completionToken': tUserName}))

            return (bu', ').join(result)
        return bu''


class PMMedalsFormatter(object):

    @classmethod
    def _extractAchievements(cls, data):
        achieves = data.get(bu'popUpRecords', [])
        result = set()
        for recordIdx, value in achieves:
            record = DB_ID_TO_RECORD[recordIdx]
            if record[0] == BADGES_BLOCK:
                continue
            factory = getAchievementFactory(record)
            if factory is not None:
                medal = factory.create(value=int(value))
                if medal is not None:
                    result.add(medal.getUserName())

        return result

    @classmethod
    def formatPopUpRecords(cls, data):
        achievementsNames = cls._extractAchievements(data)
        if not achievementsNames:
            return None
        else:
            fmt = g_settings.htmlTemplates.format(bu'battleQuestsPopUpsPM3', {bu'achievements': ((bu', ').join(achievementsNames))})
            return fmt


class LootBoxAchievesFormatter(QuestAchievesFormatter):

    @classmethod
    def _processTokens(cls, data):
        result = []
        for token in data.get(bu'tokens', {}):
            tankmanTokenResult = _processTankmanToken(token)
            if tankmanTokenResult:
                result.append(tankmanTokenResult)

        return (bu'
').join(result)

    @classmethod
    def _extractAchievements(cls, data):
        return _getAchievementsFromQuestData(data)


class LootBoxSystemAchievesFormatter(QuestAchievesFormatter):
    __itemsCache = dependency.descriptor(IItemsCache)
    _BULLET = bu'\u'

    @classmethod
    def formatQuestAchieves(cls, data, asBattleFormatter, processCustomizations=True, processTokens=True):
        extractLockedStyle(data)
        result = cls.getFormattedAchieves(data, asBattleFormatter, processCustomizations, processTokens)
        if result:
            result = [(bu'{} {}').format(cls._BULLET, s[len(cls._SEPARATOR):] if s.startswith(cls._SEPARATOR) else s) for s in result]
            return cls._SEPARATOR.join(result)
        else:
            return

    @classmethod
    def _processTokens(cls, data):
        result = []
        for token in list(data.get(bu'tokens', {})):
            if token.startswith(constants.LOOTBOX_TOKEN_PREFIX):
                tokenData = data.get(bu'tokens', {}).pop(token)
                lootBoxResult = cls.__getLootBoxString(token, tokenData)
                if lootBoxResult:
                    result.append(lootBoxResult)
            tankmanTokenResult = _processTankmanToken(token)
            if tankmanTokenResult:
                result.append(tankmanTokenResult)

        return (bu'{}{} ').format(cls._SEPARATOR, cls._BULLET).join(result)

    @classmethod
    def __getLootBoxString(cls, token, tokenData):
        lootBox = cls.__itemsCache.items.tokens.getLootBoxByTokenID(token)
        if lootBox is not None:
            name = lootBox.getUserName()
            count = tokenData.get(bu'count', 0)
            return g_settings.htmlTemplates.format(bu'systemBoxesReceived', {bu'text': name, bu'count': count})
        else:
            return bu''


class BattlePassQuestAchievesFormatter(QuestAchievesFormatter):
    __offersProvider = dependency.descriptor(IOffersDataProvider)
    _BULLET = bu'\u'

    @classmethod
    def formatQuestAchieves(cls, data, asBattleFormatter, processCustomizations=True, processTokens=True):
        extractLockedStyle(data)
        from gui.battle_pass.battle_pass_helpers import extractCompensationMoney
        dataCopy = extractCompensationMoney(data)
        formattedAchieves = cls.getFormattedAchieves(dataCopy, asBattleFormatter, processCustomizations, processTokens)
        if formattedAchieves:
            result = []
            for s in formattedAchieves:
                if s.startswith(cls._SEPARATOR):
                    s = s[len(cls._SEPARATOR):]
                s = (bu'{}{}').format(cls._BULLET, s)
                result.append(s.replace(bu' ' + cls._SEPARATOR, backport.text(R.strings.common.common.colon()) + bu' '))

            return cls._SEPARATOR.join(result)
        else:
            return

    @classmethod
    def _processTokens(cls, data):
        from gui.battle_pass.battle_pass_helpers import getOfferTokenByGift
        result = []
        styleTokens = []
        rewardChoiceTokens = {}
        lootBoxTokens = {}
        for token, tokenData in data.get(bu'tokens', {}).items():
            if token.startswith(BATTLE_PASS_CHOICE_REWARD_OFFER_GIFT_TOKENS):
                offer = cls.__offersProvider.getOfferByToken(getOfferTokenByGift(token))
                if offer is not None:
                    gift = first(offer.getAllGifts())
                    giftType = token.split(bu':')[2]
                    rewardChoiceTokens.setdefault(giftType, 0)
                    rewardChoiceTokens[giftType] += gift.giftCount * tokenData.get(bu'count', 1)
            elif token.startswith(BATTLE_PASS_TOKEN_3D_STYLE):
                styleTokens.append(token)
            elif constants.LOOTBOX_TOKEN_PREFIX in token:
                lootBoxTokens.update({token: tokenData})
            else:
                tankmanTokenResult = _processTankmanToken(token)
                if tankmanTokenResult:
                    result.append(tankmanTokenResult)

        result.extend(cls.__processStyleTokens(styleTokens))
        result.extend(cls.__processRewardChoiceTokens(rewardChoiceTokens))
        result.extend(cls.__processLootBoxTokens(lootBoxTokens))
        return (bu'{}{}').format(cls._SEPARATOR, cls._BULLET).join(result)

    @classmethod
    def _extractAchievements(cls, data):
        return _getAchievementsFromQuestData(data)

    @classmethod
    def _processLootBoxToken(cls, tokenID, count):
        return bu''

    @classmethod
    def __processLootBoxTokens(cls, tokens):
        boxesList = []
        for tokenName, tokenData in iteritems(tokens):
            if constants.LOOTBOX_TOKEN_PREFIX in tokenName:
                lootBox = cls._itemsCache.items.tokens.getLootBoxByTokenID(tokenName)
                if lootBox is not None:
                    name = lootBox.getUserName()
                    count = tokenData.get(bu'count', 0)
                    boxesList.append(g_settings.htmlTemplates.format(bu'systemBoxesReceived', {bu'text': name, bu'count': count}))

        return boxesList

    @classmethod
    def __processStyleTokens(cls, tokens):
        tokens.sort(key=(lambda x: (int(x.split(bu':')[-2]), int(x.split(bu':')[-1]))))
        return [cls.__getFormattedStyleProgress(token) for token in tokens]

    @classmethod
    def __processRewardChoiceTokens(cls, tokens):
        result = []
        rewardSelectTemplate = bu'battlePassRewardSelectToken'
        rChosenBonuses = R.strings.battle_pass.chosenBonuses.bonus
        for rewardType, count in iteritems(tokens):
            result.append(g_settings.htmlTemplates.format(rewardSelectTemplate, {bu'text': (backport.text(rChosenBonuses.dyn(rewardType)())), bu'count': count}))

        return result

    @classmethod
    def __getFormattedStyleProgress(cls, token):
        from gui.battle_pass.battle_pass_helpers import getStyleForChapter
        chapter = int(token.split(bu':')[3])
        level = int(token.split(bu':')[4])
        style = getStyleForChapter(chapter)
        text = backport.text(R.strings.battle_pass.styleProgressBonus(), styleName=style.userName, level=int2roman(level))
        return g_settings.htmlTemplates.format(bu'battlePassStyleProgressToken', {bu'text': text})


class CollectionsFormatter(QuestAchievesFormatter):
    __BULLET = bu'\u'

    @classmethod
    def formatQuestAchieves(cls, data, asBattleFormatter, processCustomizations=True, processTokens=True):
        collectionEntitlements = popCollectionEntitlements(data)
        collectionItems = cls.__formatItems(_getCollectionItemName(entitlementName) for entitlementName in collectionEntitlements if entitlementName.startswith(COLLECTION_ITEM_PREFIX_NAME))
        ordinaryItems = super(CollectionsFormatter, cls).formatQuestAchieves(data, asBattleFormatter, processCustomizations, processTokens)
        if ordinaryItems is not None:
            ordinaryItemsNames = ordinaryItems.split(cls._SEPARATOR)
            ordinaryItems = cls.__formatItems(ordinaryItemsNames)
        return cls._SEPARATOR.join((collectionItems or bu'', ordinaryItems or bu''))

    @classmethod
    def __formatItems(cls, items):
        if items:
            return cls._SEPARATOR.join((bu'{} {}').format(cls.__BULLET, itemName) for itemName in items)
        return bu''


class SeniorityAwardsInvoiceReceivedFormatter(InvoiceReceivedFormatter):
    _BULLET = bu'\u'
    _SEPARATOR = bu'<br/>' + _BULLET

    @classmethod
    def getVehiclesString(cls, vehicles, htmlTplPostfix=bu'InvoiceReceived'):
        addVehNames, _, _ = cls._getVehicleNames(vehicles)
        result = bu''
        if addVehNames:
            vehiclesString = cls._SEPARATOR.join(addVehNames)
            if len(addVehNames) > 1:
                vehiclesString = cls._SEPARATOR + vehiclesString
            result = g_settings.htmlTemplates.format(bu'vehiclesAccrued' + htmlTplPostfix, ctx={bu'vehicles': vehiclesString})
        return result


class SeniorityAwardsQuestAchievesFormatter(QuestAchievesFormatter):
    _BASIC_FORMATER = SeniorityAwardsInvoiceReceivedFormatter

    @classmethod
    def formatQuestAchieves(cls, data, asBattleFormatter, processCustomizations=True, processTokens=True):
        vehiclesData = bu''
        vehicleList = data.get(bu'vehicles', [])
        if vehicleList:
            data.pop(bu'vehicles', [])
            vehiclesData = cls._BASIC_FORMATER.getVehiclesString(vehicleList, htmlTplPostfix=bu'QuestsReceived')
        result = super(SeniorityAwardsQuestAchievesFormatter, cls).formatQuestAchieves(data, asBattleFormatter, processCustomizations, processTokens)
        if vehiclesData:
            result = cls._SEPARATOR.join((vehiclesData, result))
        return result


class BattleMattersQuestAchievesFormatter(QuestAchievesFormatter):
    __battleMattersController = dependency.descriptor(IBattleMattersController)

    @classmethod
    def _processTokens(cls, data):
        if cls.isWithSelectableReward(data):
            return text_styles.stats(backport.text(R.strings.messenger.serviceChannelMessages.battleMatters.token()))
        return bu''

    @classmethod
    def isWithSelectableReward(cls, awardsDict):
        if bu'tokens' not in awardsDict:
            return False
        else:
            mainTokenID = cls.__battleMattersController.getDelayedRewardToken()
            isWithSelectableReward = awardsDict[bu'tokens'].pop(mainTokenID, None) is not None
            if not awardsDict[bu'tokens']:
                awardsDict.pop(bu'tokens')
            return isWithSelectableReward


class WinbackQuestAchievesFormatter(QuestAchievesFormatter):
    __winbackController = dependency.descriptor(IWinbackController)

    @classmethod
    def getSelectableRewards(cls, awardsDict):
        if bu'tokens' not in awardsDict:
            return []
        return [SelectableBonus({tokenId: tokenData}) for tokenId, tokenData in iteritems(awardsDict[bu'tokens']) if cls.__winbackController.isWinbackOfferToken(tokenId)]

    @classmethod
    def formatQuestAchieves(cls, data, asBattleFormatter, processCustomizations=True, processTokens=True):
        rewards = deepcopy(data)
        discounts = cls._formatDiscounts(rewards)
        result = super(WinbackQuestAchievesFormatter, cls).formatQuestAchieves(rewards, asBattleFormatter, processCustomizations, processTokens)
        if discounts is None:
            return result
        else:
            if result is None:
                return discounts
            return cls._SEPARATOR.join((result, discounts))

    @classmethod
    def _formatDiscounts(cls, rewards):
        from gui.impl.lobby.winback.winback_bonus_packer import handleWinbackDiscounts, cutVehDiscountsFromBonuses
        descountsRes = R.strings.messenger.serviceChannelMessages.winback.awards
        results = []
        if bu'blueprints' in rewards or bu'goodies' in rewards:
            rewards, winbackRewards = cutVehDiscountsFromBonuses(rewards)
            winbackBonuses = handleWinbackDiscounts(winbackRewards)
            for bonus in winbackBonuses:
                for cd in bonus.getVehicleCDs():
                    vehicle = bonus.getVehicle(cd)
                    goodyID, blueprintCount = bonus.getResources(cd)
                    results.append(text_styles.rewards(backport.text(descountsRes.discountConcrete(), name=vehicle.userName, creditDiscount=getDiscountFromGoody(goodyID)[0], expDiscount=int(getDiscountFromBlueprint(cd, blueprintCount)))))

            if winbackBonuses:
                return backport.text(descountsRes.discountHeader()) + (bu', ').join(results)
        return

    @classmethod
    def _processTokens(cls, data):
        selectableBonuses = cls.getSelectableRewards(data)
        selectablesList = [(int(getLevelFromSelectableToken(first(bonus.getTokens()))), bonus.getType()) for bonus in selectableBonuses]
        if not selectablesList:
            return bu''
        selectablesList = sorted(selectablesList, key=(lambda item: item[0]))
        strs = []
        for selectable in selectablesList:
            level, selectableType = selectable
            strs.append(backport.text(R.strings.messenger.serviceChannelMessages.winback.awards.dyn(selectableType)(), level=int2roman(level)))

        return cls._SEPARATOR.join(strs)


class _GoodyFormatter(WaitItemsSyncFormatter):
    __goodiesCache = dependency.descriptor(IGoodiesCache)
    _VARIETY_TO_TEMPLATE = {}

    def getBoosterAdditionalParams(self, message):
        obtainedValue = message.data.get(bu'obtainedValues', {})
        resourceRows = []
        for bonusTypeName, value in iteritems(obtainedValue):
            resId = R.strings.messenger.serviceChannelMessages.boosterExpiredResourceName.dyn(bonusTypeName)
            if resId:
                resourceRows.append(g_settings.htmlTemplates.format(bu'boosterExpiredRow', ctx={bu'resourceName': (html.escape(backport.text(resId()))), 
                   bu'value': (html.escape(str(value)))}))

        if resourceRows:
            resourceRows.append(g_settings.htmlTemplates.format(bu'boosterExpiredAdditionalRow'))
        return {bu'boostersInformation': ((bu'').join(resourceRows))}

    @adisp_async
    @adisp_process
    def format(self, message, callback):
        yield lambda callback: callback(True)
        isSynced = yield self._waitForSyncItems()
        if message.data and isSynced:
            gid = message.data.get(bu'gid')
            additionalParams = {}
            goodieDescr = self.__goodiesCache.getGoodieByID(gid)
            if goodieDescr.variety == GOODIE_VARIETY.DISCOUNT:
                goodie = self.__goodiesCache.getDiscount(gid)
            elif goodieDescr.variety == GOODIE_VARIETY.BOOSTER:
                goodie = self.__goodiesCache.getBooster(gid)
                additionalParams = self.getBoosterAdditionalParams(message)
            elif goodieDescr.variety == GOODIE_VARIETY.RECERTIFICATION_FORM:
                goodie = self.__goodiesCache.getRecertificationForm(gid)
            else:
                goodie = self.__goodiesCache.getDemountKit(gid)
            if goodie:
                templateName = self._getTemplateName(goodieDescr.variety)
                if templateName:
                    ctx = self.getContext(goodie)
                    if additionalParams:
                        ctx.update(additionalParams)
                    formatted = g_settings.msgTemplates.format(templateName, ctx=ctx)
                    callback([MessageData(formatted, self._getGuiSettings(message, templateName))])
                    return
            callback([MessageData(None, None)])
        else:
            callback([MessageData(None, None)])
        return

    def getContext(self, goodie):
        ctx = {bu'boosterName': (goodie.userName)}
        return ctx

    def canBeEmpty(self):
        return True

    def _getTemplateName(self, goodieType):
        return self._VARIETY_TO_TEMPLATE.get(goodieType)


class GoodyRemovedFormatter(_GoodyFormatter):
    _VARIETY_TO_TEMPLATE = {(GOODIE_VARIETY.BOOSTER): bu'boosterEnded'}


class GoodiesExpiredFormatter(WaitItemsSyncFormatter):

    @classmethod
    def _buildCtx(cls, message):
        count = message.data.get(bu'expiredCount', 0)
        boosterCountInfo = g_settings.htmlTemplates.format(bu'boosterExpiredCount', ctx={bu'boosterCount': (html.escape(str(count)))})
        return {bu'boosterExpiredCount': boosterCountInfo}

    @adisp_async
    @adisp_process
    def format(self, message, callback):
        yield lambda callback: callback(True)
        isSynced = yield self._waitForSyncItems()
        if message.data and isSynced:
            templateName = bu'boosterExpired'
            ctx = self._buildCtx(message)
            formatted = g_settings.msgTemplates.format(templateName, ctx=ctx)
            callback([MessageData(formatted, self._getGuiSettings(message, templateName))])
            return
        else:
            callback([MessageData(None, None)])
            return

    def canBeEmpty(self):
        return True


class GoodyDisabledFormatter(_GoodyFormatter):
    _VARIETY_TO_TEMPLATE = {(GOODIE_VARIETY.DEMOUNT_KIT): bu'demountKitDisabled', 
       (GOODIE_VARIETY.BOOSTER): bu'boosterDisabled'}


class GoodieEnabledFormatter(_GoodyFormatter):
    _VARIETY_TO_TEMPLATE = {(GOODIE_VARIETY.DEMOUNT_KIT): bu'demountKitEnabled'}


class TelecomStatusFormatter(WaitItemsSyncFormatter):
    __itemsCache = dependency.descriptor(IItemsCache)
    __lobbyContext = dependency.descriptor(ILobbyContext)

    @adisp_async
    @adisp_process
    def format(self, message, callback):
        isSynced = yield self._waitForSyncItems()
        formatted, settings = (None, None)
        if isSynced:
            try:
                template = bu'telecomVehicleStatus'
                ctx = self.__getMessageContext(message.data)
                settings = self._getGuiSettings(message, template)
                formatted = g_settings.msgTemplates.format(template, ctx, data={bu'timestamp': (time.time())})
            except Exception:
                _logger.error(bu'Can't format telecom status message %s', message)
                _logger.exception(bu'TelecomStatusFormatter catches exception')

        messageData = MessageData(formatted, settings)
        callback([messageData])
        return

    @staticmethod
    def __addProviderToRes(res, provider):
        return res.dyn(provider, res.default)

    def __getMessageContext(self, data):
        key = bu'vehicleUnblocked' if data[bu'orderStatus'] else bu'vehicleBlocked'
        vehTypeDescrs = data[bu'vehTypeCompDescrs']
        provider = bu''
        if vehTypeDescrs:
            bundleId = data[bu'bundleID']
            telecomConfig = self.__lobbyContext.getServerSettings().telecomConfig
            provider = telecomConfig.getInternetProvider(bundleId)
        providerLocName = bu''
        if provider:
            providerLocRes = R.strings.menu.internet_provider.dyn(provider)
            providerLocName = backport.text(providerLocRes.name()) if providerLocRes else bu''
        msgctx = {bu'vehicles': (self.__getVehicleUserNames(vehTypeDescrs)), bu'provider': providerLocName}
        ctx = {}
        resShortcut = R.strings.system_messages.telecom
        for txtBlock in (u'title', u'comment', u'subcomment'):
            ctx[txtBlock] = backport.text(self.__addProviderToRes(resShortcut.notifications.dyn(key).dyn(txtBlock), provider)(), **msgctx)

        return ctx

    @classmethod
    def __getVehicleUserNames(cls, vehTypeCompDescrs):
        itemGetter = cls._itemsCache.items.getItemByCD
        return (bu', ').join(itemGetter(vehicleCD).userName for vehicleCD in vehTypeCompDescrs)


class TelecomReceivedInvoiceFormatter(InvoiceReceivedFormatter):
    __itemsCache = dependency.descriptor(IItemsCache)
    __lobbyContext = dependency.descriptor(ILobbyContext)

    @staticmethod
    def invoiceHasCrew(data):
        dataEx = data.get(bu'data', {})
        hasCrew = False
        vehicles = dataEx.get(bu'vehicles', {})
        for vehicle in vehicles:
            if vehicles[vehicle].get(bu'tankmen', None):
                hasCrew = True

        return hasCrew

    @staticmethod
    def invoiceHasBrotherhood(data):
        dataEx = data.get(bu'data', {})
        hasBrotherhood = False
        vehicles = dataEx.get(bu'vehicles', {})
        for vehicle in vehicles:
            tankmens = vehicles[vehicle].get(bu'tankmen', [])
            for tman in tankmens:
                if isinstance(tman, bytes):
                    tankmanDecsr = tankmen.TankmanDescr(compactDescr=tman)
                    if bu'brotherhood' in tankmanDecsr.freeSkills:
                        hasBrotherhood = True
                        break
                elif bu'brotherhood' in tman.get(bu'freeSkills', []):
                    hasBrotherhood = True
                    break

        return hasBrotherhood

    @staticmethod
    def _addProviderToRes(res, provider):
        return res.dyn(provider, res.default)

    def _getProvider(self, data):
        telecomConfig = self.__lobbyContext.getServerSettings().telecomConfig
        return telecomConfig.getInternetProvider(data[bu'bundleID'])

    @classmethod
    def _isValidCD(cls, vehCompDescr):
        return vehCompDescr > 0

    def _getVehicles(self, data):
        dataEx = data.get(bu'data', {})
        if not dataEx:
            return
        else:
            vehicles = [
             dataEx.get(bu'vehicles', {})]
            rentedVehNames = None
            if vehicles:
                _, _, rentedVehNames = self._getVehicleNames(vehicles)
            return rentedVehNames

    def _getMessageTemplateKey(self, data):
        return bu'telecomVehicleReceived'

    def _getMessageContext(self, data, vehicleNames):
        msgctx = {}
        hasCrew = self.invoiceHasCrew(data)
        if hasCrew:
            if self.invoiceHasBrotherhood(data):
                skills = bu' (%s)' % backport.text(R.strings.crew_perks.brotherhood.name())
            else:
                skills = bu''
            msgctx[bu'crew'] = backport.text(self._addProviderToRes(R.strings.system_messages.telecom.notifications.vehicleReceived.crew, self._getProvider(data)), skills=skills)
        else:
            msgctx[bu'crew'] = bu''
        msgctx[bu'vehicles'] = (bu', ').join(vehicleNames)
        msgctx[bu'datetime'] = self._getOperationTimeString(data)
        ctx = {}
        resShortcut = R.strings.system_messages.telecom.notifications.vehicleReceived
        for txtBlock in (u'title', u'comment', u'subcomment'):
            ctx[txtBlock] = backport.text(self._addProviderToRes(resShortcut.dyn(txtBlock), self._getProvider(data))(), **msgctx)

        return ctx

    def _formatData(self, assetType, data):
        vehicleNames = self._getVehicles(data)
        if not vehicleNames:
            return None
        else:
            return g_settings.msgTemplates.format(self._getMessageTemplateKey(data), ctx=self._getMessageContext(data, vehicleNames), data={bu'timestamp': (time.time())})


class TelecomRemovedInvoiceFormatter(TelecomReceivedInvoiceFormatter):

    @classmethod
    def _isValidCD(cls, vehCompDescr):
        return vehCompDescr < 0

    def _getMessageTemplateKey(self, data):
        return bu'telecomVehicleRemoved'

    def _getVehicles(self, data):
        dataEx = data.get(bu'data', {})
        if not dataEx:
            return
        else:
            vehicles = [
             dataEx.get(bu'vehicles', {})]
            removedVehNames = None
            if vehicles:
                _, removedVehNames, _ = self._getVehicleNames(vehicles)
            return removedVehNames

    def _getMessageContext(self, data, vehicleNames):
        provider = self._getProvider(data)
        providerLocTariff = bu''
        if provider != bu'':
            providerLocRes = R.strings.menu.internet_provider.dyn(provider)
            providerLocTariff = backport.text(providerLocRes.tariff()) if providerLocRes else bu''
        msgctx = {bu'vehicles': ((bu', ').join(vehicleNames)), bu'datetime': (self._getOperationTimeString(data)), 
           bu'tariff': providerLocTariff}
        ctx = {}
        resShortcut = R.strings.system_messages.telecom.notifications.vehicleRemoved
        for txtBlock in (u'title', u'comment', u'subcomment'):
            ctx[txtBlock] = backport.text(self._addProviderToRes(resShortcut.dyn(txtBlock), provider)(), **msgctx)

        return ctx


class PrbVehicleKickFormatter(ServiceChannelFormatter):
    __itemsCache = dependency.descriptor(IItemsCache)
    typeKick = bu'prbVehicleKick'

    def format(self, message, *args):
        formatted = None
        data = message.data
        vehInvID = data.get(bu'vehInvID', None)
        self.__itemsCache.items.getVehicle(vehInvID)
        if vehInvID:
            vehicle = self.__itemsCache.items.getVehicle(vehInvID)
            if vehicle:
                formatted = g_settings.msgTemplates.format(self.typeKick, ctx={bu'vehName': (vehicle.userName)})
        return [MessageData(formatted, self._getGuiSettings(message, self.typeKick))]


class PrbVehicleKickFilterFormatter(PrbVehicleKickFormatter):
    typeKick = bu'prbVehicleKickFilter'


class PrbVehicleMaxCountKickFormatter(ServiceChannelFormatter):
    __itemsCache = dependency.descriptor(IItemsCache)

    def format(self, message, *args):
        formatted = None
        data = message.data
        vehInvID = data.get(bu'vehInvID', None)
        if vehInvID:
            vehicle = self.__itemsCache.items.getVehicle(vehInvID)
            if vehicle:
                formatted = g_settings.msgTemplates.format(bu'prbVehicleMaxCountKick', ctx={bu'vehName': (vehicle.userName)})
        return [MessageData(formatted, self._getGuiSettings(message, bu'prbVehicleMaxCountKick'))]


class RotationGroupLockFormatter(ServiceChannelFormatter):

    def format(self, message, *args):
        templateKey = self._getMessageTemplateKey()
        if isinstance(message.data, list):
            groups = (bu', ').join(map(str, message.data))
        else:
            groups = message.data
        formatted = g_settings.msgTemplates.format(templateKey, ctx={bu'groupNum': groups})
        return [
         MessageData(formatted, self._getGuiSettings(message, templateKey))]

    def _getMessageTemplateKey(self):
        return bu'RotationGroupLock'


class RotationGroupUnlockFormatter(RotationGroupLockFormatter):

    def _getMessageTemplateKey(self):
        return bu'RotationGroupUnlock'


class RankedQuestAchievesFormatter(QuestAchievesFormatter):
    __rankAwardsFormatters = tuple((currency, getBWFormatter(currency)) for currency in Currency.ALL)
    __offersDP = dependency.descriptor(IOffersDataProvider)
    __awardsStyles = {(Currency.CREDITS): (text_styles.credits), 
       (Currency.GOLD): (text_styles.gold), 
       (Currency.CRYSTAL): (text_styles.crystal), 
       (Currency.EVENT_COIN): (text_styles.eventCoin), 
       (Currency.BPCOIN): (text_styles.bpcoin)}

    def packRankAwards(self, awardsDict):
        result = [
         self._processTokens(awardsDict)]
        result.extend(self.packAwards(awardsDict, self.__rankAwardsFormatters))
        otherStr = self.formatQuestAchieves(awardsDict, asBattleFormatter=False)
        if otherStr:
            result.append(otherStr)
        return EOL.join(result)

    def packAwards(self, awardsDict, formattersList):
        result = []
        for awardName, extractor in formattersList:
            award = None
            if awardName in awardsDict:
                award = awardsDict.pop(awardName)
            if award is not None:
                value = extractor(award)
                if value and value != bu'0':
                    result.append(self.__packAward(awardName, value))

        return result

    @classmethod
    def _processTokens(cls, data):
        tokensAmount = cls.__getYearPointsAmount(data)
        processedTokens = []
        if tokensAmount > 0:
            processedTokens.append(backport.text(R.strings.system_messages.ranked.notifications.bonusName.yearPoints(), yearPoints=text_styles.stats(tokensAmount)))
        selectableTokensAmount = cls.__getSelectableAwardCount(data)
        if selectableTokensAmount > 0:
            processedTokens.append(backport.text(R.strings.system_messages.ranked.notifications.bonusName.selectableReward(), selectableRewardCount=text_styles.stats(selectableTokensAmount)))
        data.pop(bu'tokens', None)
        return EOL.join(processedTokens)

    @classmethod
    def __getYearPointsAmount(cls, awardsDict):
        return awardsDict.get(bu'tokens', {}).get(YEAR_POINTS_TOKEN, {}).get(bu'count', 0)

    @classmethod
    def __getSelectableAwardCount(cls, awardsDict):
        awardMainTokenID = YEAR_AWARD_SELECTABLE_OPT_DEVICE_PREFIX
        result = 0
        for tokenID in awardsDict.get(bu'tokens', {}):
            if tokenID.startswith(awardMainTokenID):
                result += int(tokenID.split(bu':')[-1])

        return result

    def __packAward(self, key, value):
        return (bu'{} {}').format(backport.text(R.strings.system_messages.ranked.notifications.bonusName.dyn(key)()), self.__awardsStyles.get(key, text_styles.stats)(value))


class BRQuestsFormatter(TokenQuestsFormatter):
    __eventsCache = dependency.descriptor(IEventsCache)

    @adisp_async
    @adisp_process
    def format(self, message, callback):
        isSynced = yield self._waitForSyncItems()
        if isSynced:
            completedQuestIDs = message.data.get(bu'completedQuestIDs', set())
            messages = self.__formatEveryLevel(completedQuestIDs, message.data.copy())
            callback([MessageData(formattedMessage, self._getGuiSettings(message)) for formattedMessage in messages])
        else:
            callback([MessageData(None, self._getGuiSettings(message))])
        return

    def __formatEveryLevel(self, completedQuestIDs, data):
        formattedMessage = None
        formattedLevels = {}
        quests = self.__eventsCache.getHiddenQuests()
        for questID in completedQuestIDs:
            quest = quests.get(questID)
            if quest is not None:
                levelID = self.__getLevel(quest)
                textID = R.strings.system_messages.royale.notifications.singleLevel.text()
                formattedLevels[levelID] = backport.text(textID, level=levelID)

        if formattedLevels:
            formattedMessage = g_settings.msgTemplates.format(bu'BrLevelQuest', ctx={bu'levelsBlock': (EOL.join([formattedLevels[key] for key in sorted(formattedLevels)])), 
               bu'awardsBlock': (self._packTitleAwards(data))})
        return [
         formattedMessage]

    def _packTitleAwards(self, awardsDict):
        return self._achievesFormatter.formatQuestAchieves(awardsDict, asBattleFormatter=False) or bu''

    @classmethod
    def __getLevel(cls, quest):
        return str(quest.getID().split(bu':')[-1])


class RankedQuestFormatter(WaitItemsSyncFormatter):
    __eventsCache = dependency.descriptor(IEventsCache)
    __rankedController = dependency.descriptor(IRankedBattlesController)

    def __init__(self):
        super(RankedQuestFormatter, self).__init__()
        self.__achievesFormatter = RankedQuestAchievesFormatter()
        return

    @adisp_async
    @adisp_process
    def format(self, message, callback=None):
        isSynced = yield self._waitForSyncItems()
        if isSynced:
            completedQuestIDs = message.data.get(bu'completedQuestIDs', set())
            messages = self.__formatRankedQuests(completedQuestIDs, message.data.copy())
            callback([MessageData(formattedMessage, self._getGuiSettings(message)) for formattedMessage in messages])
        else:
            callback([MessageData(None, self._getGuiSettings(message))])
        return

    def __formatRankedQuests(self, completedQuestIDs, data):
        formattedMessage = None
        formattedRanks = {}
        quests = self.__eventsCache.getHiddenQuests()
        qualificationBattles = 0
        for questID in completedQuestIDs:
            quest = quests.get(questID)
            if quest is not None and quest.isForRank():
                rankID = quest.getRank()
                division = self.__rankedController.getDivision(rankID)
                textID = R.strings.system_messages.ranked.notifications.singleRank.text()
                if division.isQualification():
                    if isQualificationQuestID(questID):
                        textID = R.strings.ranked_battles.awards.gotQualificationQuest()
                        qualificationBattles = getQualificationBattlesCountFromID(questID)
                    else:
                        textID = R.strings.system_messages.ranked.notifications.qualificationFinish()
                formattedRanks[rankID] = backport.text(textID, rankName=division.getRankUserName(rankID), divisionName=division.getUserName(), count=qualificationBattles)

        if formattedRanks:
            formattedMessage = g_settings.msgTemplates.format(bu'rankedRankQuest', ctx={bu'ranksBlock': (EOL.join([formattedRanks[key] for key in sorted(formattedRanks)])), 
               bu'awardsBlock': (self.__achievesFormatter.packRankAwards(data))})
        return [
         formattedMessage]


class PersonalMissionFailedFormatter(WaitItemsSyncFormatter):
    _eventsCache = dependency.descriptor(IEventsCache)
    _template = bu'PersonalMissionFailedMessage'

    @adisp_async
    @adisp_process
    def format(self, message, callback=None):
        isSynced = yield self._waitForSyncItems()
        if message.data and isSynced:
            data = message.data
            potapovQuestIDs = data.get(bu'questIDs')
            if potapovQuestIDs:
                questsDict = {}
                for questID in potapovQuestIDs:
                    if questID and personal_missions.g_cache.isPersonalMission(questID):
                        pmType = personal_missions.g_cache.questByUniqueQuestID(questID)
                        quest = self._eventsCache.getPersonalMissions().getAllQuests().get(pmType.id)
                        questsDict.setdefault(pmType.id, [])
                        questsDict[pmType.id].append(quest)

                for questID, questList in iteritems(questsDict):
                    quest = first(questList)
                    operation = self._eventsCache.getPersonalMissions().getAllOperations().get(quest.getOperationID())
                    ctx = {bu'questID': questID, 
                       bu'operation': (operation.getShortUserName()), 
                       bu'missionShortName': (quest.getShortUserName()), 
                       bu'missionName': (quest.getUserName())}
                    formatted = g_settings.msgTemplates.format(self._template, ctx=ctx, data={bu'savedData': {bu'questID': questID}})
                    settings = self._getGuiSettings(message, self._template, messageType=message.type)
                    settings.showAt = BigWorld.time()
                    callback([MessageData(formatted, settings)])

            else:
                callback([MessageData(None, None)])
        else:
            callback([MessageData(None, None)])
        return


class CustomizationChangedFormatter(WaitItemsSyncFormatter):
    _template = bu'CustomizationRemoved'

    @adisp_async
    @adisp_process
    def format(self, message, callback=None):
        from gui.customization.shared import SEASON_TYPE_TO_NAME, SEASONS_ORDER
        isSynced = yield self._waitForSyncItems()
        if message.data and isSynced:
            data = message.data
            vehicleIntCD = first(data)
            vehicleData = data[vehicleIntCD]
            vehicle = self._itemsCache.items.getItemByCD(vehicleIntCD)
            data = {bu'savedData': {bu'vehicleIntCD': vehicleIntCD}}
            text = backport.text(R.strings.messenger.serviceChannelMessages.sysMsg.removeCustomizations(), vehicle=vehicle.userName)
            seasonTexts = {}
            for season, seasonData in iteritems(vehicleData):
                items = []
                for itemIntCD, count in iteritems(seasonData):
                    item = self._itemsCache.items.getItemByCD(itemIntCD)
                    formattedItem = backport.text(R.strings.messenger.serviceChannelMessages.sysMsg.customizations.item(), itemType=item.userType, itemName=item.userName, count=count)
                    items.append(formattedItem)

                if items:
                    seasonName = SEASON_TYPE_TO_NAME.get(season)
                    formattedSeason = backport.text(R.strings.messenger.serviceChannelMessages.sysMsg.customizations.map.dyn(seasonName)()) + (bu', ').join(items) + bu'.'
                    seasonTexts[season] = bu'
' + formattedSeason

            for season in SEASONS_ORDER:
                if season in seasonTexts:
                    text += seasonTexts[season]

            formatted = g_settings.msgTemplates.format(self._template, {bu'text': text}, data=data)
            settings = self._getGuiSettings(message, self._template, messageType=message.type)
            settings.showAt = BigWorld.time()
            callback([MessageData(formatted, settings)])
        else:
            callback([MessageData(None, None)])
        return


class LootBoxAutoOpenFormatter(WaitItemsSyncFormatter):
    __MESSAGE_TEMPLATE = bu'LootBoxRewardsSysMessage'

    def __init__(self, subFormatters=()):
        super(LootBoxAutoOpenFormatter, self).__init__()
        self._achievesFormatter = LootBoxAchievesFormatter()
        self.__subFormatters = subFormatters
        return

    @adisp_async
    @adisp_process
    def format(self, message, callback):
        isSynced = yield self._waitForSyncItems()
        messageDataList = []
        if isSynced and message.data:
            openedBoxesIDs = set(message.data.keys())
            for subFormatter in self.__collectSubFormatters():
                subBoxesIDs = subFormatter.getBoxesOfThisGroup(message.data)
                if subBoxesIDs:
                    if subFormatter.isAsync():
                        result = yield subFormatter.format(message)
                    else:
                        result = subFormatter.format(message)
                    if result:
                        messageDataList.extend(result)
                    openedBoxesIDs.difference_update(subBoxesIDs)

            if openedBoxesIDs:
                messageData = self.__formatSimpleBoxes(message, openedBoxesIDs)
                if messageData is not None:
                    messageDataList.append(messageData)
        if messageDataList:
            callback(messageDataList)
            return
        else:
            callback([MessageData(None, None)])
            return

    def __formatSimpleBoxes(self, message, openedBoxesIDs):
        data = message.data
        openedBoxesIDs.difference_update({bu'rewards', bu'boxIDs'})
        oldRewards, _ = data.pop(bu'rewards', {}), data.pop(bu'boxIDs', None)
        allRewards = getMergedBonusesFromDicts([data[bID][bu'rewards'] for bID in openedBoxesIDs] + [oldRewards])
        fmt = self._achievesFormatter.formatQuestAchieves(allRewards, asBattleFormatter=False, processTokens=False)
        formattedRewards = g_settings.msgTemplates.format(self.__MESSAGE_TEMPLATE, ctx={bu'text': fmt})
        settingsRewards = self._getGuiSettings(message, self.__MESSAGE_TEMPLATE)
        settingsRewards.showAt = BigWorld.time()
        return MessageData(formattedRewards, settingsRewards)

    def __collectSubFormatters(self):
        self.__subFormatters = self.__subFormatters or collectLootBoxAutoOpenSubFormatters()
        return self.__subFormatters


class ProgressiveRewardFormatter(WaitItemsSyncFormatter):
    _template = bu'ProgressiveRewardMessage'

    @adisp_async
    @adisp_process
    def format(self, message, callback=None):
        isSynced = yield self._waitForSyncItems()
        if message.data and isSynced:
            data = message.data
            if bu'rewards' in data and bu'level' in data:
                fmt = QuestAchievesFormatter.formatQuestAchieves(data[bu'rewards'], False)
                if fmt:
                    formatted = g_settings.msgTemplates.format(self._template, ctx={bu'text': fmt})
                    settings = self._getGuiSettings(message, self._template)
                    settings.showAt = BigWorld.time()
                    callback([MessageData(formatted, settings)])
                else:
                    callback([MessageData(None, None)])
            else:
                callback([MessageData(None, None)])
        else:
            callback([MessageData(None, None)])
        return


class PiggyBankSmashedFormatter(ServiceChannelFormatter):
    _template = bu'CurrencyReservesOpenedMessage'
    _ROWS = (
     (
      CREDITS_VALUE_KEY, bu'currencyReserveCredits', backport.getIntegralFormat),
     (
      GOLD_VALUE_KEY, bu'currencyReserveGold', backport.getGoldFormat),
     (
      FREE_XP_VALUE_KEY, bu'currencyReserveFreeXP', backport.getIntegralFormat))

    def format(self, message, *args):
        if not message.data:
            return []
        rows = []
        for key, rowTemplate, formatValue in self._ROWS:
            amount = message.data.get(key)
            if not amount:
                continue
            rows.append(g_settings.htmlTemplates.format(rowTemplate, {key: (formatValue(amount))}))

        if not rows:
            return []
        formatted = g_settings.msgTemplates.format(self._template, {bu'rows': ((bu'').join(rows))})
        return [MessageData(formatted, self._getGuiSettings(message, self._template))]


class BlackMapRemovedFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'BlackMapRemovedMessage'
    __REASONS_SETTINGS = {(MapRemovalReason.MAP_DISABLED): {bu'text': (R.strings.messenger.serviceChannelMessages.blackMapRemoved.mapDisabled()), 
                                         bu'priority': (NotificationPriorityLevel.MEDIUM)}, 
       (MapRemovalReason.SLOT_DISABLED): {bu'text': (R.strings.messenger.serviceChannelMessages.blackMapRemoved.slotDisabled()), 
                                          bu'priority': (NotificationPriorityLevel.LOW)}}

    def format(self, message, *args):
        if message.data:
            mapIDs = message.data.get(bu'mapIDs')
            reason = message.data.get(bu'reason')
            if mapIDs is None or reason not in self.__REASONS_SETTINGS:
                return [MessageData(None, None)]
            mapNames = []
            for mapID in mapIDs:
                if mapID in ArenaType.g_cache:
                    mapNames.append(i18n.makeString(ArenaType.g_cache[mapID].name))

            settings = self.__REASONS_SETTINGS[reason]
            text = backport.text(settings[bu'text'], mapNames=(bu',').join(mapNames))
            formatted = g_settings.msgTemplates.format(self.__TEMPLATE, {bu'text': text})
            guiSettings = self._getGuiSettings(message, self.__TEMPLATE, priorityLevel=settings[bu'priority'])
            return [
             MessageData(formatted, guiSettings)]
        else:
            return [
             MessageData(None, None)]


class EnhancementRemovedFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'EnhancementRemovedMessage'

    def format(self, message, *args):
        if message.data:
            text = backport.text(R.strings.messenger.serviceChannelMessages.enhancements.removed())
            formatted = g_settings.msgTemplates.format(self.__TEMPLATE, {bu'text': text})
            guiSettings = self._getGuiSettings(message, self.__TEMPLATE, priorityLevel=NotificationPriorityLevel.MEDIUM)
            return [
             MessageData(formatted, guiSettings)]
        else:
            return [
             MessageData(None, None)]


class EnhancementsWipedFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'EnhancementsWipedMessage'

    def format(self, message, *args):
        if message.data:
            text = backport.text(R.strings.messenger.serviceChannelMessages.enhancements.wiped())
            formatted = g_settings.msgTemplates.format(self.__TEMPLATE, {bu'text': text})
            guiSettings = self._getGuiSettings(message, self.__TEMPLATE, priorityLevel=NotificationPriorityLevel.MEDIUM)
            return [
             MessageData(formatted, guiSettings)]
        else:
            return [
             MessageData(None, None)]


class EnhancementsWipedOnVehiclesFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'EnhancementsWipedOnVehiclesMessage'

    def format(self, message, *args):
        if message.data:
            vehCompDescriptors = message.data.get(bu'vehicles', set())
            vehNames = [getUserName(vehicles_core.getVehicleType(vehCD)) for vehCD in vehCompDescriptors]
            vehNames = (bu', ').join(vehNames)
            text = backport.text(R.strings.messenger.serviceChannelMessages.enhancements.wipedOnVehicles())
            formatted = g_settings.msgTemplates.format(self.__TEMPLATE, {bu'text': text, bu'vehicleNames': vehNames})
            guiSettings = self._getGuiSettings(message, self.__TEMPLATE, priorityLevel=NotificationPriorityLevel.MEDIUM)
            return [
             MessageData(formatted, guiSettings)]
        else:
            return [
             MessageData(None, None)]


class BattlePassRewardFormatter(WaitItemsSyncFormatter):
    __itemsCache = dependency.descriptor(IItemsCache)
    __battlePass = dependency.descriptor(IBattlePassController)
    __collections = dependency.descriptor(ICollectionsSystemController)
    __REWARD_TEMPLATE = bu'BattlePassRewardSysMessage'
    __COLLECTION_ITEMS_TEMPLATE = bu'CollectionItemsSysMessage'
    __PROGRESSION_BUTTON_TEMPLATE = bu'BattlePassRewardWithProgressionButtonMessage'
    __CURRENCY_TEMPLATE_KEY = bu'battlePassCurrency'
    __MESSAGES = R.strings.messenger.serviceChannelMessages

    @adisp_async
    @adisp_process
    def format(self, message, callback=None):
        isSynced = yield self._waitForSyncItems()
        resultMessage = MessageData(None, None)
        collectionResultMessage = MessageData(None, None)
        if message.data and isSynced:
            data = message.data
            if bu'reward' in data and bu'ctx' in data:
                rewards = data.get(bu'reward')
                ctx = data.get(bu'ctx')
                reason = ctx.get(bu'reason')
                collectionEntitlements = popCollectionEntitlements(rewards)
                description = bu''
                additionalText = bu''
                template = self.__REWARD_TEMPLATE
                header = backport.text(self.__MESSAGES.battlePassReward.header.default())
                priorityLevel = None
                savedData = None
                if reason == BattlePassRewardReason.PURCHASE_BATTLE_PASS:
                    if not rewards:
                        callback([])
                    header, description, priorityLevel, additionalText = self.__makeAfterBattlePassPurchase(ctx)
                if reason == BattlePassRewardReason.PURCHASE_BATTLE_PASS_WITH_LEVELS:
                    header, description, priorityLevel, additionalText = self.__makeAfterBattlePassWithLevelsPurchase(ctx)
                elif reason == BattlePassRewardReason.PURCHASE_BATTLE_PASS_MULTIPLE:
                    callback([])
                    return
                if reason == BattlePassRewardReason.PURCHASE_BATTLE_PASS_LEVELS:
                    header, description, priorityLevel, additionalText = self.__makeAfterLevelsPurchase(ctx)
                elif reason == BattlePassRewardReason.SELECT_CHAPTER:
                    description, template, priorityLevel, additionalText, savedData = self.__makeAfterChapterSelect(ctx)
                elif reason in (BattlePassRewardReason.INVOICE, BattlePassRewardReason.BATTLE):
                    description, template, priorityLevel, additionalText, savedData = self.__makeAfterBattle(ctx)
                formattedBonuses = BattlePassQuestAchievesFormatter.formatQuestAchieves(rewards, False)
                if formattedBonuses is None:
                    formattedBonuses = bu''
                if formattedBonuses and additionalText:
                    additionalText = bu'<br/>' + additionalText
                starterPackText = self.__makeStarterPackText(message.data.get(bu'starterPack'))
                if starterPackText:
                    additionalText = starterPackText + additionalText
                formatted = g_settings.msgTemplates.format(template, ctx={bu'header': header, 
                   bu'description': description, bu'text': formattedBonuses, bu'additionalText': additionalText}, data={bu'savedData': savedData})
                settings = self._getGuiSettings(message, template, messageType=message.type)
                settings.showAt = BigWorld.time()
                if priorityLevel is not None:
                    settings.priorityLevel = priorityLevel
                resultMessage = MessageData(formatted, settings)
                if collectionEntitlements and self.__collections.isEnabled():
                    collectionResultMessage = self.__makeCollectionMessage(collectionEntitlements, message)
        callback([resultMessage, collectionResultMessage])
        return

    def __makeAfterBattle(self, ctx):
        newLevel = ctx.get(bu'newLevel')
        prevLevel = ctx.get(bu'prevLevel')
        additionalText = bu''
        savedData = None
        chapterID = ctx.get(bu'chapter')
        chapterName = backport.text(R.strings.battle_pass.chapter.fullName.num(chapterID)())
        priorityLevel = NotificationPriorityLevel.LOW
        if self.__battlePass.isExtraChapter(chapterID):
            if self.__battlePass.isFinalLevel(chapterID, newLevel):
                description = backport.text(self.__MESSAGES.battlePassReward.battle.chapterFinal.text(), chapter=text_styles.credits(chapterName))
            else:
                description = backport.text(self.__MESSAGES.battlePassReward.battle.newLevel.text(), newLevel=text_styles.credits(newLevel), chapter=text_styles.credits(chapterName))
            template = self.__PROGRESSION_BUTTON_TEMPLATE
            savedData = {bu'chapterID': chapterID}
        elif not self.__battlePass.isCompleted():
            if not self.__battlePass.isFinalLevel(chapterID, newLevel):
                if self.__battlePass.isHoliday():
                    description = backport.text(self.__MESSAGES.battlePassHReward.battle.newLevel.text(), newLevel=text_styles.credits(newLevel))
                else:
                    description = backport.text(self.__MESSAGES.battlePassReward.battle.newLevel.text(), newLevel=text_styles.credits(newLevel), chapter=text_styles.credits(chapterName))
            elif self.__battlePass.isHoliday():
                description = backport.text(self.__MESSAGES.battlePassHReward.battle.chapterFinal.text(), chapter=text_styles.credits(chapterName))
            else:
                description = backport.text(self.__MESSAGES.battlePassReward.battle.chapterFinal.text(), chapter=text_styles.credits(chapterName))
            template = self.__PROGRESSION_BUTTON_TEMPLATE
            savedData = {bu'chapterID': chapterID}
        elif isPostProgressionChapter(chapterID):
            levelsDiff = newLevel - prevLevel
            if levelsDiff > 1:
                description = backport.text(self.__MESSAGES.battlePassReward.postProgression.newLevels.text(), amount=levelsDiff)
            else:
                description = backport.text(self.__MESSAGES.battlePassReward.postProgression.newLevel.text())
            template = self.__PROGRESSION_BUTTON_TEMPLATE
            savedData = {bu'chapterID': chapterID}
            priorityLevel = NotificationPriorityLevel.MEDIUM
        elif self.__battlePass.isHoliday():
            description = backport.text(self.__MESSAGES.battlePassHReward.battle.final.text(), chapter=text_styles.credits(chapterName))
            template = self.__PROGRESSION_BUTTON_TEMPLATE
            additionalText = backport.text(self.__MESSAGES.battlePassReward.battle.final.additionalText())
        else:
            description = backport.text(self.__MESSAGES.battlePassReward.battle.final.text(), season=self.__battlePass.getSeasonNum())
            template = self.__REWARD_TEMPLATE
        return (description, template, priorityLevel, additionalText, savedData)

    def __makeAfterLevelsPurchase(self, ctx):
        chapterID = ctx.get(bu'chapter')
        currentLevel = ctx.get(bu'newLevel')
        prevLevel = ctx.get(bu'prevLevel')
        chapter = text_styles.credits(backport.text(R.strings.battle_pass.chapter.fullName.num(chapterID)()))
        header = backport.text(self.__MESSAGES.battlePassReward.header.buyProgress())
        levelCount = currentLevel - prevLevel
        if self.__battlePass.isExtraChapter(chapterID) and self.__battlePass.isFinalLevel(chapterID, currentLevel):
            description = backport.text(self.__MESSAGES.battlePassReward.battle.chapterFinal.text(), chapter=chapter)
        elif self.__battlePass.isFinalLevel(chapterID, currentLevel):
            if self.__battlePass.isRegularProgressionCompleted():
                if self.__battlePass.isHoliday():
                    description = backport.text(self.__MESSAGES.battlePassHReward.battle.final.text(), chapter=chapter)
                else:
                    description = backport.text(self.__MESSAGES.battlePassReward.battle.final.text(), season=self.__battlePass.getSeasonNum())
            elif self.__battlePass.isHoliday():
                description = backport.text(self.__MESSAGES.battlePassHReward.battle.chapterFinal.text(), chapter=chapter)
            else:
                description = backport.text(self.__MESSAGES.battlePassReward.battle.chapterFinal.text(), chapter=chapter)
        else:
            level = currentLevel + 1
            text = self.__MESSAGES.battlePassHReward.buyProgress.text() if self.__battlePass.isHoliday() else self.__MESSAGES.battlePassReward.buyProgress.text()
            description = backport.text(text, levelCount=text_styles.credits(levelCount), currentLevel=text_styles.credits(level), chapter=chapter)
        price = self.__itemsCache.items.shop.getBattlePassLevelCost().get(Currency.GOLD, 0) * levelCount
        additionalText = self.__makeCurrencyString(Currency.GOLD, price)
        priorityLevel = NotificationPriorityLevel.LOW
        return (
         header, description, priorityLevel, additionalText)

    def __makeAfterBattlePassPurchase(self, ctx):
        chapterID = ctx.get(bu'chapter')
        header = backport.text(self.__MESSAGES.battlePassReward.header.buyBP())
        chapterName = text_styles.credits(backport.text(R.strings.battle_pass.chapter.fullName.num(chapterID)()))
        if self.__battlePass.isHoliday():
            description = backport.text(self.__MESSAGES.battlePassHReward.buyWithRewards.text())
            additionalText = bu''
        else:
            description = backport.text(self.__MESSAGES.battlePassReward.buyWithRewards.text())
            additionalText = (bu'{}<br/>').format(backport.text(self.__MESSAGES.battlePassReward.buyWithRewards.additionalText(), chapter=chapterName))
        additionalText = (bu'').join((additionalText, self.__makePriceString(chapterID)))
        priorityLevel = NotificationPriorityLevel.LOW
        return (
         header, description, priorityLevel, additionalText)

    def __makeAfterBattlePassWithLevelsPurchase(self, ctx):
        chapterID = ctx.get(bu'chapter')
        levelsCount = ctx.get(bu'newLevel', 0) - ctx.get(bu'prevLevel', 0)
        header = backport.text(self.__MESSAGES.battlePassReward.header.buyBPWithLevels())
        description = backport.text(self.__MESSAGES.battlePassReward.buyBPWithLevels.text(), chapter=text_styles.credits(backport.text(R.strings.battle_pass.chapter.fullName.num(chapterID)())))
        priceAmount = self.__getChapterPrice(chapterID) + self.__getLevelsPrice(levelsCount)
        additionalText = self.__makeCurrencyString(Currency.GOLD, priceAmount)
        priorityLevel = NotificationPriorityLevel.LOW
        return (
         header, description, priorityLevel, additionalText)

    def __makeAfterChapterSelect(self, ctx):
        chapterID = ctx.get(bu'chapter')
        newLevel = ctx.get(bu'newLevel')
        additionalText = bu''
        template = self.__REWARD_TEMPLATE
        savedData = None
        if self.__battlePass.isCompleted() and not isPostProgressionChapter(chapterID):
            if self.__battlePass.isHoliday():
                chapterName = backport.text(R.strings.battle_pass.chapter.fullName.num(chapterID)())
                description = backport.text(self.__MESSAGES.battlePassHReward.battle.final.text(), chapter=text_styles.credits(chapterName))
                template = self.__PROGRESSION_BUTTON_TEMPLATE
                additionalText = bu''
            else:
                description = backport.text(self.__MESSAGES.battlePassReward.battle.final.text(), season=self.__battlePass.getSeasonNum())
                template = self.__REWARD_TEMPLATE
                additionalText = bu''
        elif self.__battlePass.isFinalLevel(chapterID, newLevel):
            chapterName = backport.text(R.strings.battle_pass.chapter.fullName.num(chapterID)())
            description = backport.text(self.__MESSAGES.battlePassReward.battle.chapterFinal.text(), chapter=text_styles.credits(chapterName))
            template = self.__PROGRESSION_BUTTON_TEMPLATE
            savedData = {bu'chapterID': chapterID}
        else:
            description = backport.text(self.__MESSAGES.battlePassReward.activateChapter.text())
        priorityLevel = NotificationPriorityLevel.LOW
        return (
         description, template, priorityLevel, additionalText, savedData)

    def __makePriceString(self, chapterID):
        return self.__makeCurrencyString(*next(iter(viewitems(self.__battlePass.getBattlePassCost(chapterID)))))

    def __getChapterPrice(self, chapterID):
        return next(iter(viewvalues(self.__battlePass.getBattlePassCost(chapterID))))

    def __getLevelsPrice(self, levelsCount):
        return self.__itemsCache.items.shop.getBattlePassLevelCost().get(Currency.GOLD, 0) * levelsCount

    def __makeCurrencyString(self, currency, amount):
        if amount:
            return g_settings.htmlTemplates.format(self.__CURRENCY_TEMPLATE_KEY, {bu'currency': (backport.text(self.__MESSAGES.battlePassReward.buy.dyn(currency)())), bu'amount': (getBWFormatter(currency)(amount))})
        return bu''

    def __makeStarterPackText(self, starterPack):
        if starterPack:
            formattedBonuses = BattlePassQuestAchievesFormatter.formatQuestAchieves(starterPack, False) or bu''
            breakLine = backport.text(self.__MESSAGES.battlePassReward.breakLine())
            text = backport.text(self.__MESSAGES.battlePassReward.buySingle.starterPack())
            return (bu'').join([breakLine, text, breakLine, formattedBonuses, breakLine])
        return bu''

    def __makeCollectionMessage(self, entitlements, message):
        messages = R.strings.collections.notifications
        collectionID = int(first(entitlements).split(bu'_')[-2])
        collection = self.__collections.getCollection(collectionID)
        feature = backport.text(messages.feature.dyn(collection.name)())
        season = backport.text(messages.season.dyn(collection.name)())
        title = backport.text(messages.title.collectionName(), feature=feature, season=season)
        text = backport.text(messages.newItemsReceived.text(), items=CollectionsFormatter.formatQuestAchieves({bu'entitlements': entitlements}, False))
        formatted = g_settings.msgTemplates.format(self.__COLLECTION_ITEMS_TEMPLATE, ctx={bu'title': title, bu'text': text}, data={bu'savedData': {bu'collectionId': collectionID}})
        return MessageData(formatted, self._getGuiSettings(message, self.__COLLECTION_ITEMS_TEMPLATE, messageType=SYS_MESSAGE_TYPE.collectionsItems.index()))


class BattlePassBoughtFormatter(WaitItemsSyncFormatter):
    __battlePass = dependency.descriptor(IBattlePassController)
    __MESSAGES = R.strings.messenger.serviceChannelMessages

    @adisp_async
    @adisp_process
    def format(self, message, callback=None):
        isSynced = yield self._waitForSyncItems()
        resultMessage = MessageData(None, None)
        if message.data and isSynced:
            chapterID = message.data.get(bu'chapter')
            if chapterID == NON_CHAPTER_ID:
                template = bu'BattlePassBuyMultipleMessage'
                starterPack = message.data.get(bu'starterPack') or {}
                formatted = g_settings.msgTemplates.format(bu'BattlePassBuyMultipleMessage', ctx={bu'header': (backport.text(self.__MESSAGES.battlePassReward.buyMultiple.text())), 
                   bu'text': (self.__makeStarterPackText(chapterID, starterPack))})
                settings = self._getGuiSettings(message, template)
                settings.showAt = BigWorld.time()
                resultMessage = MessageData(formatted, settings)
            elif not self.__battlePass.getLevelInChapter(chapterID):
                starterPack = message.data.get(bu'starterPack') or {}
                template = bu'BattlePassBuySysMessage'
                formatted = g_settings.msgTemplates.format(template, ctx={bu'header': (backport.text(self.__MESSAGES.battlePassReward.header.buyBP())), 
                   bu'description': (self.__makeDescription(chapterID)), 
                   bu'text': (self.__makeStarterPackText(chapterID, starterPack)), 
                   bu'additionalText': (self.__makeAdditionalText(chapterID))})
                settings = self._getGuiSettings(message, template)
                settings.showAt = BigWorld.time()
                resultMessage = MessageData(formatted, settings)
        callback([resultMessage])
        return

    def __makeStarterPackText(self, chapterID, starterPack):
        if starterPack:
            formattedBonuses = BattlePassQuestAchievesFormatter.formatQuestAchieves(starterPack, False) or bu''
            if chapterID != NON_CHAPTER_ID:
                text = backport.text(self.__MESSAGES.battlePassReward.buySingle.starterPack())
            else:
                text = backport.text(self.__MESSAGES.battlePassReward.buyMultiple.starterPack())
            breakLine = backport.text(self.__MESSAGES.battlePassReward.breakLine())
            return (bu'').join([breakLine, text, breakLine, formattedBonuses, breakLine])
        return bu''

    def __makeDescription(self, chapterID):
        if self.__battlePass.isHoliday():
            return backport.text(self.__MESSAGES.battlePassHReward.buyWithoutRewards.text())
        chapterName = backport.text(R.strings.battle_pass.chapter.fullName.num(chapterID)())
        return backport.text(self.__MESSAGES.battlePassReward.buyWithoutRewards.text(), chapter=text_styles.credits(chapterName))

    def __makeAdditionalText(self, chapterID):
        cost = self.__battlePass.getBattlePassCost(chapterID)
        if cost is None or not cost:
            return bu''
        currency, amount = next(iter(viewitems(cost)))
        priceText = g_settings.htmlTemplates.format(bu'battlePassCurrency', {bu'currency': (backport.text(self.__MESSAGES.battlePassReward.buy.dyn(currency)())), bu'amount': (getBWFormatter(currency)(amount))}) if amount else bu''
        breakLine = backport.text(self.__MESSAGES.battlePassReward.breakLine())
        chapter = backport.text(R.strings.battle_pass.chapter.fullName.num(chapterID)())
        if not self.__battlePass.isHoliday():
            text = backport.text(self.__MESSAGES.battlePassReward.buyWithoutRewards.additionalText(), chapter=chapter)
        else:
            text = bu''
        return breakLine.join([text, priceText])


class BattlePassReachedCapFormatter(WaitItemsSyncFormatter):
    __itemsCache = dependency.descriptor(IItemsCache)
    __template = bu'BattlePassReachedCapMessage'

    @adisp_async
    @adisp_process
    def format(self, message, callback=None):
        isSynced = yield self._waitForSyncItems()
        resultMessage = MessageData(None, None)
        if message.data and isSynced:
            data = message.data
            vehCD = data.get(bu'vehTypeCompDescr')
            limitPoints = data.get(bu'vehiclePoints')
            bonusPoints = data.get(bu'bonusPoints')
            if vehCD and limitPoints and bonusPoints:
                text = backport.text(R.strings.messenger.serviceChannelMessages.battlePass.reachedCap.text(), vehName=self.__itemsCache.items.getItemByCD(vehCD).userName, bonusPoints=text_styles.neutral(bonusPoints))
                formatted = g_settings.msgTemplates.format(self.__template, {bu'text': text})
                resultMessage = MessageData(formatted, self._getGuiSettings(message, self.__template))
        callback([resultMessage])
        return


class BattlePassStyleReceivedFormatter(WaitItemsSyncFormatter):
    __itemsCache = dependency.descriptor(IItemsCache)
    __battlePass = dependency.descriptor(IBattlePassController)
    __template = bu'BattlePassStyleReceivedMessage'

    @adisp_async
    @adisp_process
    def format(self, message, callback=None):
        isSynced = yield self._waitForSyncItems()
        resultMessage = MessageData(None, None)
        if message.data and isSynced:
            data = message.data
            rewardTypes = self.__battlePass.getFreeFinalRewardTypes(data.get(bu'chapter'))
            text = bu''
            noPaidRewards = not self.__battlePass.getPaidFinalRewardTypes(data.get(bu'chapter'))
            if FinalReward.PROGRESSIVE_STYLE in rewardTypes and noPaidRewards:
                styleCD = data.get(bu'styleCD')
                if styleCD is not None:
                    text = backport.text(R.strings.messenger.serviceChannelMessages.battlePass.styleChosen.text(), name=self.__itemsCache.items.getItemByCD(styleCD).userName)
            if text:
                header = backport.text(R.strings.messenger.serviceChannelMessages.battlePass.styleChosen.header())
                formatted = g_settings.msgTemplates.format(self.__template, {bu'header': header, bu'text': text})
                resultMessage = MessageData(formatted, self._getGuiSettings(message, self.__template))
        callback([resultMessage])
        return


class BattlePassSeasonEndFormatter(WaitItemsSyncFormatter):
    __battlePass = dependency.descriptor(IBattlePassController)
    __itemsCache = dependency.descriptor(IItemsCache)
    __template = bu'BattlePassSeasonEndMessage'
    __rewardTemplate = bu'battlePassDefaultRewardReceived'
    _BULLET = bu'\u'

    @adisp_async
    @adisp_process
    def format(self, message, callback=None):
        isSynced = yield self._waitForSyncItems()
        resultMessage = MessageData(None, None)
        if message.data and isSynced:
            data = message.data
            rewards = data.get(bu'data')
            if rewards is not None:
                if self.__battlePass.isHoliday():
                    description = backport.text(R.strings.system_messages.battlePassH.seasonEnd.text())
                else:
                    description = backport.text(R.strings.system_messages.battlePass.seasonEnd.text())
                formattedBonuses = BattlePassQuestAchievesFormatter.formatQuestAchieves(rewards, False)
                if formattedBonuses is None:
                    formattedBonuses = bu''
                formatted = g_settings.msgTemplates.format(self.__template, {bu'description': description, bu'text': formattedBonuses})
                resultMessage = MessageData(formatted, self._getGuiSettings(message, self.__template))
        callback([resultMessage])
        return


class BattlePassPostProgressionActivatedFormatter(ServiceChannelFormatter):
    __template = bu'BattlePassPostProgressionActivatedMessage'

    def format(self, message, *args):
        text = backport.text(R.strings.messenger.serviceChannelMessages.battlePass.postProgressionActivated.text())
        formatted = g_settings.msgTemplates.format(self.__template, {bu'text': text})
        return [
         MessageData(formatted, self._getGuiSettings(message, self.__template))]


class BattlePassPostProgressionPausedFormatter(ServiceChannelFormatter):
    __template = bu'BattlePassPostProgressionPausedMessage'

    def format(self, message, *args):
        text = backport.text(R.strings.messenger.serviceChannelMessages.battlePass.postProgressionPaused.text())
        formatted = g_settings.msgTemplates.format(self.__template, {bu'text': text})
        return [
         MessageData(formatted, self._getGuiSettings(message, self.__template))]


class EpicLevelUpFormatter(WaitItemsSyncFormatter):
    __itemsCache = dependency.descriptor(IItemsCache)
    __epicController = dependency.descriptor(IEpicBattleMetaGameController)
    __template = bu'EpicLevelUpMessage'
    __iconPrefix = bu'epicSysMsgLevel'
    __rewardTemplate = bu'epicDefaultRewardReceived'
    __gotLevelTemplate = bu'epicGotLevel'

    @adisp_async
    @adisp_process
    def format(self, message, callback=None):
        isSynced = yield self._waitForSyncItems()
        resultMessage = MessageData(None, None)
        if message.data and isSynced:
            battleResults = message.data
            sysMsgExtraData = battleResults.get(bu'sysMsgExtraData')
            newLevel, _ = sysMsgExtraData.get(bu'metaLevel')
            battleResults[bu'epicAbilityPoints'] = sysMsgExtraData.get(bu'epicAbilityPoints')
            icon = self.__iconPrefix + str(self._getLevelUpIconId(newLevel))
            title = backport.text(R.strings.system_messages.epicBattles.levelUp.title())
            levelCongrats = backport.text(R.strings.system_messages.epicBattles.levelUp.body.levelCongrats(), tier=newLevel)
            body = g_settings.htmlTemplates.format(self.__gotLevelTemplate, {bu'levelCongrats': levelCongrats})
            awards = backport.text(R.strings.system_messages.epicBattles.levelUp.awards())
            achieves = EpicQuestAchievesFormatter.formatQuestAchieves(battleResults, False)
            formatted = g_settings.msgTemplates.format(self.__template, {bu'title': title, bu'body': body, bu'awards': awards, bu'achieves': achieves}, data={bu'icon': icon, bu'savedData': sysMsgExtraData})
            settings = self._getGuiSettings(message, self.__template)
            settings.showAt = BigWorld.time()
            resultMessage = MessageData(formatted, settings)
        callback([resultMessage])
        return

    @staticmethod
    def _getLevelUpIconId(level):
        if level is None:
            return 0
        else:
            for index, levelRange in enumerate(EPIC_BATTLE_LEVEL_IMAGE_INDEX):
                if level in levelRange:
                    return index

            return


class EpicQuestAchievesFormatter(QuestAchievesFormatter):
    __offersProvider = dependency.descriptor(IOffersDataProvider)
    __itemsCache = dependency.descriptor(IItemsCache)
    __goodiesCache = dependency.descriptor(IGoodiesCache)
    _SEPARATOR = bu'<br>'
    __rEpicReward = R.strings.messenger.serviceChannelMessages.epicReward
    __rewardTemplate = bu'epicLevelUpReward'
    __GOODIE_ITEMS = {(GOODIE_VARIETY.MENTORING_LICENSE): {bu'shopItem': bu'mentoringLicenses', 
                                            bu'goodieCache': bu'getMentoringLicense', 
                                            bu'rClass': bu'mentoringLicense_gift'}, 
       (GOODIE_VARIETY.RECERTIFICATION_FORM): {bu'shopItem': bu'recertificationForms', 
                                               bu'goodieCache': bu'getRecertificationForm', 
                                               bu'rClass': bu'recertificationForm_gift'}}

    @classmethod
    def formatQuestAchieves(cls, data, asBattleFormatter, processCustomizations=True, processTokens=True):
        result = []
        cls.__processBattlePassPoints(data, result)
        cls.__processAbilityPoints(data, result)
        cls.__processCrystal(data, result)
        cls.__processTokens(data, result)
        cls.__processCrewBook(data, result)
        cls.__processGoodiesResult(data, result)
        return cls._SEPARATOR.join(result)

    @classmethod
    def __processCrewBook(cls, data, result):
        items = data.get(bu'items', {})
        for itemCD, count in iteritems(items):
            item = cls.__itemsCache.items.getItemByCD(itemCD)
            if item:
                if item.descriptor.type == CREW_BOOK_RARITY.UNIVERSAL_BROCHURE:
                    cls.applyQuestsAchieveResult(count, cls.__rEpicReward.brochure_gift(), result)
                elif item.descriptor.type == CREW_BOOK_RARITY.UNIVERSAL:
                    cls.applyQuestsAchieveResult(count, cls.__rEpicReward.universalBook_gift(), result)
                else:
                    LOG_ERROR(bu'Unused item type', item.descriptor.type)
            else:
                LOG_ERROR(bu'Not exists item in cache', itemCD)

        return

    @classmethod
    def getGoodieCount(cls, goodieID, ginfo, itemInShop, goodiesCacheGetter):
        count = 0
        if goodieID in itemInShop:
            cacheItem = goodiesCacheGetter(goodieID)
            if cacheItem is not None and cacheItem.enabled:
                count = ginfo.get(bu'count')
        return count

    @classmethod
    def applyQuestsAchieveResult(cls, count, messengerID, result):
        if count > 0:
            message = cls.__makeQuestsAchieve(cls.__rewardTemplate, text=backport.text(messengerID), count=count)
            if message:
                result.append(message)
        return

    @classmethod
    def __processGoodiesResult(cls, data, result):
        goodieResultData = {}
        getGoodieByID = cls.__goodiesCache.getGoodieByID
        for goodieID, ginfo in iteritems(data.get(bu'goodies', {})):
            goodieDescr = getGoodieByID(goodieID)
            if goodieDescr:
                goodieItem = cls.__GOODIE_ITEMS.get(goodieDescr.variety)
                if goodieItem:
                    shopItem = getattr(cls.__itemsCache.items.shop, goodieItem[bu'shopItem'])
                    goodieCache = getattr(cls.__goodiesCache, goodieItem[bu'goodieCache'])
                    messengerID = getattr(cls.__rEpicReward, goodieItem[bu'rClass'])()
                    goodieResultData.setdefault(messengerID, 0)
                    goodieResultData[messengerID] += cls.getGoodieCount(goodieID, ginfo, shopItem, goodieCache)

        for messengerID, count in iteritems(goodieResultData):
            if count:
                cls.applyQuestsAchieveResult(count, messengerID, result)

        return

    @classmethod
    def __processCrystal(cls, data, result):
        crystal = data.get(Currency.CRYSTAL, 0)
        cls.applyQuestsAchieveResult(crystal, cls.__rEpicReward.crystal(), result)
        return

    @classmethod
    def __processBattlePassPoints(cls, data, result):
        value = sum(points for points in itervalues(data.get(bu'battlePassPoints', {}).get(bu'vehicles', {})))
        cls.applyQuestsAchieveResult(value, cls.__rEpicReward.battlePassPoints(), result)
        return

    @classmethod
    def __processAbilityPoints(cls, data, result):
        value = data.get(bu'epicAbilityPoints', 0)
        cls.applyQuestsAchieveResult(value, cls.__rEpicReward.epicAbilityPoints(), result)
        return

    @classmethod
    def __processTokens(cls, data, result):
        from gui.battle_pass.battle_pass_helpers import getOfferTokenByGift
        rewardChoiceTokens = {}
        for token, tokenData in iteritems(data.get(bu'tokens', {})):
            from epic_constants import EPIC_OFFER_TOKEN_PREFIX
            if token.startswith(EPIC_OFFER_TOKEN_PREFIX):
                offer = cls.__offersProvider.getOfferByToken(getOfferTokenByGift(token))
                if offer is None:
                    LOG_ERROR((bu'Offer for {} token not found').format(token))
                else:
                    gift = first(offer.getAllGifts())
                    giftType = token.split(bu':')[2]
                    rewardChoiceTokens.setdefault(giftType, 0)
                    rewardChoiceTokens[giftType] += gift.giftCount * tokenData.get(bu'count', 1)

        rBonuses = R.strings.messenger.serviceChannelMessages.epicReward
        for rewardType, count in iteritems(rewardChoiceTokens):
            message = g_settings.htmlTemplates.format(cls.__rewardTemplate, {bu'text': (backport.text(rBonuses.dyn(rewardType)())), bu'count': count})
            result.append(message)

        return

    @classmethod
    def __makeQuestsAchieve(cls, key, **kwargs):
        return g_settings.htmlTemplates.format(key, kwargs)


class EpicSeasonEndFormatter(WaitItemsSyncFormatter):
    __itemsCache = dependency.descriptor(IItemsCache)
    __template = bu'EpicSeasonEndMessage'
    __rewardTemplate = bu'epicDefaultRewardReceived'

    @adisp_async
    @adisp_process
    def format(self, message, callback=None):
        isSynced = yield self._waitForSyncItems()
        resultMessage = MessageData(None, None)
        if message.data and isSynced:
            data = message.data
            rewards = data.get(bu'data')
            if rewards is not None:
                title = backport.text(R.strings.system_messages.epicBattles.seasonEnd.title())
                description = backport.text(R.strings.system_messages.epicBattles.seasonEnd.text())
                text = []
                if bu'items' in rewards:
                    text.extend(self.__formatItemsStrings(rewards[bu'items']))
                formatted = g_settings.msgTemplates.format(self.__template, {bu'title': title, bu'description': description, bu'text': ((bu'<br>').join(text))})
                resultMessage = MessageData(formatted, self._getGuiSettings(message, self.__template))
        callback([resultMessage])
        return

    def __formatItemsStrings(self, items):
        rewardStrings = []
        for itemCD, count in iteritems(items):
            itemTypeID, _, _ = vehicles_core.parseIntCompactDescr(itemCD)
            if itemTypeID == I_T.crewBook:
                rewardStrings.append(self.__formatCrewBookString(itemCD, count))
            elif itemTypeID in (I_T.equipment, I_T.optionalDevice):
                rewardStrings.append(self.__formatRewardChoiceTokenString(itemCD, count, itemTypeID))

        return rewardStrings

    def __formatRewardChoiceTokenString(self, itemCD, count, itemTypeID):
        typeName = ITEM_TYPE_NAMES[itemTypeID]
        item = self.__itemsCache.items.getItemByCD(itemCD)
        textRes = R.strings.system_messages.epicBattles.seasonEnd.rewards.dyn(typeName)()
        text = backport.text(textRes, name=item.userName)
        return g_settings.htmlTemplates.format(self.__rewardTemplate, {bu'text': text, bu'count': count})

    def __formatCrewBookString(self, itemCD, count):
        item = self.__itemsCache.items.getItemByCD(itemCD)
        text = backport.text(R.strings.system_messages.epicBattles.seasonEnd.rewards.crewBook(), name=item.userName)
        return g_settings.htmlTemplates.format(self.__rewardTemplate, {bu'text': text, bu'count': count})


class BattlePassFreePointsUsedFormatter(ServiceChannelFormatter):
    __battlePass = dependency.descriptor(IBattlePassController)
    __template = bu'BattlePassFreePointsUsedMessage'

    def format(self, message, *args):
        resultMessage = MessageData(None, None)
        if message.data:
            data = message.data
            chapterID = data.get(bu'chapter')
            pointsDiff = data.get(bu'diffPoints')
            if not (chapterID is None or pointsDiff is None):
                header = backport.text(R.strings.messenger.serviceChannelMessages.battlePass.freePointsUsed.header())
                if not isPostProgressionChapter(chapterID):
                    chapterName = backport.text(R.strings.battle_pass.chapter.fullName.num(chapterID)())
                    text = backport.text(R.strings.messenger.serviceChannelMessages.battlePass.freePointsUsed.text(), chapter=text_styles.credits(chapterName), points=pointsDiff)
                else:
                    text = backport.text(R.strings.messenger.serviceChannelMessages.battlePass.freePointsUsed.postProgression.text(), points=pointsDiff)
                formatted = g_settings.msgTemplates.format(self.__template, {bu'header': header, bu'text': text})
                resultMessage = MessageData(formatted, self._getGuiSettings(message, self.__template))
        return [
         resultMessage]


class CollectibleVehiclesUnlockedFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'UnlockedCollectibleVehiclesMessage'

    def format(self, message, *args):
        data = message.data
        if data:
            nationID = data.get(bu'nationID')
            level = data.get(bu'level')
            if nationID is not None and nationID < len(NAMES):
                formatted = g_settings.msgTemplates.format(self.__TEMPLATE, {bu'header': (backport.text(R.strings.messenger.serviceChannelMessages.vehicleCollector.unlockLevel.header())), 
                   bu'text': (backport.text(R.strings.messenger.serviceChannelMessages.vehicleCollector.unlockLevel.text(), level=int2roman(level), nation=backport.text(R.strings.nations.dyn(NAMES[nationID]).genetiveCase())))})
                return [
                 MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE))]
        return [
         MessageData(None, None)]


class TechTreeActionDiscountFormatter(ServiceChannelFormatter):
    __template = bu'TechTreeActionDiscountMessage'

    def format(self, message, *args):
        actionName = message.get(bu'actionName', None)
        timeLeft = message.get(bu'timeLeft', None)
        single = message.get(bu'single', True)
        textKey = R.strings.system_messages.techtree.action.text
        if actionName is not None and timeLeft is not None:
            formatted = g_settings.msgTemplates.format(self.__template, {bu'header': (backport.text(R.strings.system_messages.techtree.action.header(), actionName=actionName)), 
               bu'text': (backport.text(textKey() if single else textKey.closest())), 
               bu'timeLeft': (getTillTimeByResource(timeLeft, R.strings.menu.Time.timeLeftShort, useMinutesRoundUp=True))})
            return [
             MessageData(formatted, self._getGuiSettings(message, self.__template))]
        else:
            return [
             MessageData(None, None)]


class BlueprintsConvertSaleFormatter(ServiceChannelFormatter):
    __templates = {(BCSActionState.STARTED): bu'BlueprintsConvertSaleStartMessage', 
       (BCSActionState.PAUSED): bu'BlueprintsConvertSalePauseMessage', 
       (BCSActionState.RESTORE): bu'BlueprintsConvertSaleRestoreMessage', 
       (BCSActionState.END): bu'BlueprintsConvertSaleEndMessage'}

    def format(self, message, *args):
        actionName = message.get(bu'state', None)
        if actionName is not None and actionName in self.__templates:
            formatted = g_settings.msgTemplates.format(self.__templates[actionName], {bu'header': (backport.text(R.strings.messenger.serviceChannelMessages.blueprintsConvertSale.header())), 
               bu'text': (backport.text(R.strings.messenger.serviceChannelMessages.blueprintsConvertSale.dyn(actionName.value)())), 
               bu'button': (backport.text(R.strings.messenger.serviceChannelMessages.blueprintsConvertSale.button()))})
            return [
             MessageData(formatted, self._getGuiSettings(message, self.__templates[actionName]))]
        else:
            return [
             MessageData(None, None)]


class CustomizationProgressFormatter(WaitItemsSyncFormatter):
    itemsCache = dependency.descriptor(IItemsCache)

    @adisp_async
    @adisp_process
    def format(self, message, callback):
        from gui.customization.shared import checkIsFirstProgressionDecalOnVehicle
        priorityLevel = NotificationPriorityLevel.MEDIUM
        isSynced = yield self._waitForSyncItems()
        if isSynced and message.data:
            messageData = []
            for vehicleCD, items in iteritems(message.data):
                vehicleName = self.itemsCache.items.getItemByCD(vehicleCD).shortUserName if vehicleCD != UNBOUND_VEH_KEY else bu''
                isFirst = checkIsFirstProgressionDecalOnVehicle(vehicleCD, items.keys())
                for itemCD, level in iteritems(items):
                    itemName = self.itemsCache.items.getItemByCD(itemCD).userName
                    text = self.__getMessageText(itemName, level, vehicleName)
                    if vehicleName:
                        template = bu'ProgressiveItemUpdatedMessage'
                        ctx = {bu'text': text}
                    else:
                        template = bu'notificationsCenterMessage_1'
                        ctx = {bu'topic': bu'', bu'body': text}
                    data = {bu'savedData': {bu'itemIntCD': itemCD, 
                                       bu'vehicleIntCD': vehicleCD, 
                                       bu'toProjectionDecals': True}}
                    guiSettings = self._getGuiSettings(message, template, priorityLevel=priorityLevel, messageType=message.type)
                    formatted = g_settings.msgTemplates.format(template, ctx, data=data)
                    messageData.append(MessageData(formatted, guiSettings))

                if isFirst:
                    text = backport.text(R.strings.messenger.serviceChannelMessages.sysMsg.customizationProgress.editStyleUnlocked(), vehicleName=vehicleName)
                    ctx = {bu'text': text}
                    template = bu'ProgressiveItemUpdatedMessage'
                    data = {bu'savedData': {bu'vehicleIntCD': vehicleCD, 
                                       bu'toStyle': True}}
                    guiSettings = self._getGuiSettings(message, template, priorityLevel=priorityLevel, messageType=message.type)
                    formatted = g_settings.msgTemplates.format(template, ctx, data=data)
                    messageData.append(MessageData(formatted, guiSettings))

            callback(messageData)
        else:
            callback([MessageData(None, None)])
        return

    @staticmethod
    def __getMessageText(itemName, level, vehicleName=bu''):
        text = bu''
        if vehicleName:
            if level == 1:
                text = backport.text(R.strings.messenger.serviceChannelMessages.sysMsg.customizationProgress.itemReceived(), itemName=itemName, vehicleName=vehicleName)
            elif level > 1:
                text = backport.text(R.strings.messenger.serviceChannelMessages.sysMsg.customizationProgress.itemUpdated(), level=level, itemName=itemName, vehicleName=vehicleName)
        elif level == 1:
            text = backport.text(R.strings.messenger.serviceChannelMessages.sysMsg.customizationProgress.itemReceivedNotAutoBound(), itemName=itemName)
        elif level > 1:
            text = backport.text(R.strings.messenger.serviceChannelMessages.sysMsg.customizationProgress.itemUpdatedNotAutoBound(), level=level, itemName=itemName)
        return text


class CustomizationProgressionChangedFormatter(WaitItemsSyncFormatter):
    REQUIRED_KEYS = {
     bu'custType', bu'id', bu'prevLevel', bu'actualLevel'}
    IGNORE = {GUI_ITEM_TYPE.PROJECTION_DECAL}

    @adisp_async
    @adisp_process
    def format(self, message, callback=None):
        result = [MessageData(None, None)]
        isSynced = yield self._waitForSyncItems()
        if isSynced and message.data and set(message.data.keys()) == self.REQUIRED_KEYS:
            data = message.data
            prevLevel = data[bu'prevLevel']
            actualLevel = data[bu'actualLevel']
            item = getCustomizationItem(data[bu'id'], data[bu'custType'])
            if item is None or item.itemTypeID in self.IGNORE or actualLevel == 0:
                callback(result)
                return
            if actualLevel > prevLevel:
                operation = bu'up'
            elif actualLevel < prevLevel:
                operation = bu'down'
            else:
                callback(result)
                return
            messageR = R.strings.system_messages.customization.progression.dyn(operation).dyn(item.itemFullTypeName)
            if messageR.exists():
                messageString = backport.text(messageR(), item.userName, int2roman(actualLevel))
            else:
                _logger.warning(bu'%s doesn't have message for custType: %s', self.__class__.__name__, item.itemFullTypeName)
                callback(result)
                return
            formatted = g_settings.msgTemplates.format(bu'CustomizationProgressionMessage', ctx={bu'message': messageString})
            result = [
             MessageData(formatted, self._getGuiSettings(message))]
        callback(result)
        return


class PrbEventEnqueueDataFormatter(ServiceChannelFormatter):
    __itemsCache = dependency.descriptor(IItemsCache)

    def format(self, message, *args):
        formatted = g_settings.msgTemplates.format(bu'prbWrongEnqueueDataKick', ctx={})
        return [MessageData(formatted, self._getGuiSettings(message, bu'prbWrongEnqueueDataKick'))]


class DogTagFormatter(ServiceChannelFormatter):

    @cached_property
    def serviceMessageSource(self):
        return R.strings.messenger.serviceChannelMessages.dogTags

    @cached_property
    def viewTypes(self):
        viewTypeSource = {(ComponentViewType.ENGRAVING): (self.serviceMessageSource.viewType.engraving()), (ComponentViewType.BACKGROUND): (self.serviceMessageSource.viewType.background())}
        return viewTypeSource

    def getViewTypeText(self, viewType):
        return backport.text(self.viewTypes[viewType])


class DogTagComponentUnlockFormatter(DogTagFormatter):

    def format(self, message, *args):
        if not message:
            return []
        title = backport.text(self.serviceMessageSource.unlockMessage.title())
        lines = []
        composer = dogTagComposer
        for data in message.data:
            component = componentConfigAdapter.getComponentById(int(data))
            if component.purpose == ComponentPurpose.COUPLED:
                if component.viewType == ComponentViewType.ENGRAVING and any(component.coupledComponentId == value for value in message.data):
                    dogTagName = backport.text(R.strings.dogtags.component.engraving.coupled.num(int(data)).dyn(bu'title')())
                    lines.append(backport.text(R.strings.messenger.serviceChannelMessages.dogTags.coupled(), name=dogTagName))
            else:
                viewTypeText = self.getViewTypeText(component.viewType)
                name = composer.getComponentTitle(component.componentId) or bu'No name'
                lines.append((bu'{} "{}"').format(viewTypeText, name))

        messageString = (bu'<br/>').join(lines)
        ctx = {bu'title': title, bu'message': messageString}
        templateKey = bu'DogTagComponentUnlockMessage'
        formatted = g_settings.msgTemplates.format(templateKey, ctx=ctx)
        return [MessageData(formatted, self._getGuiSettings(message))]


class DogTagComponentGradingFormatter(DogTagFormatter):
    grades = {0: bu'I', 1: bu'II', 
       2: bu'III', 
       3: bu'IV', 
       4: bu'V', 
       5: bu'VI', 
       6: bu'VII', 
       7: bu'VIII', 
       8: bu'IX', 
       9: bu'X', 
       10: bu'XI', 
       11: bu'XII', 
       12: bu'XIII', 
       13: bu'XIV', 
       14: bu'XV'}

    def format(self, message, *args):
        if not message:
            return []
        title = backport.text(self.serviceMessageSource.gradingMessage.title())
        lines = []
        composer = dogTagComposer
        for data in message.data:
            compId, grade = data
            component = componentConfigAdapter.getComponentById(int(compId))
            viewTypeText = self.getViewTypeText(component.viewType)
            name = composer.getComponentTitle(component.componentId) or bu'No name'
            levelUpToText = backport.text(self.serviceMessageSource.gradingMessage.levelUpToText())
            gradingText = self.grades.get(int(grade), bu'No Data')
            lines.append((bu'{viewTypeText} "{name}" {levelUpToText} {gradingText}').format(viewTypeText=viewTypeText, name=name, levelUpToText=levelUpToText, gradingText=gradingText))

        messageString = (bu'<br/>').join(lines)
        ctx = {bu'title': title, bu'message': messageString}
        templateKey = bu'DogTagComponentGradingMessage'
        formatted = g_settings.msgTemplates.format(templateKey, ctx=ctx)
        return [MessageData(formatted, self._getGuiSettings(message))]


class DedicationRewardFormatter(ServiceChannelFormatter):
    _template = bu'DedicationRewardMessage'

    @classmethod
    def _getCountOfCustomizations(cls, rewards):
        customizations = rewards.get(bu'customizations', [])
        totalCount = 0
        for customizationItem in customizations:
            totalCount += customizationItem[bu'value']

        return totalCount

    def format(self, message, *args):
        result = [
         MessageData(None, None)]
        if message.data:
            data = message.data
            if bu'ctx' in data and bu'rewards' in data:
                ctx = data[bu'ctx']
                rewards = data[bu'rewards']
                battleCount = ctx.get(bu'reason', 0)
                medalName = _getAchievementsFromQuestData(rewards)
                decalsCount = self._getCountOfCustomizations(rewards)
                if battleCount and medalName and decalsCount:
                    text = backport.text(R.strings.messenger.serviceChannelMessages.dedicationReward.text(), battlesCount=battleCount, medalName=medalName[0], decalsCount=decalsCount)
                    formatted = g_settings.msgTemplates.format(self._template, {bu'text': text})
                    result = [
                     MessageData(formatted, self._getGuiSettings(message, self._template))]
        return result


class MapboxStartedFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'MapboxStartedMessage'

    def format(self, message, *args):
        formatted = g_settings.msgTemplates.format(self.__TEMPLATE)
        return [MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE))]


class MapboxEndedFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'Mapbox{}Message'
    __REWARDS_LEFT_MSG = bu'Ended'
    __NO_REWARDS_LEFT_MSG = bu'EndedNoRewards'

    def format(self, message, *args):
        rewards = message.get(bu'rewards')
        if rewards is not None:
            template = self.__TEMPLATE.format(self.__REWARDS_LEFT_MSG)
            resultRewards = {}
            mergeRewards(resultRewards, {reward[bu'name']: reward[bu'value'] for reward in rewards})
            formatted = g_settings.msgTemplates.format(template, {bu'header': (backport.text(R.strings.messenger.serviceChannelMessages.mapbox.congrats.title())), 
               bu'text': (backport.text(R.strings.messenger.serviceChannelMessages.mapbox.eventEnded.text())), 
               bu'achieves': (QuestAchievesFormatter.formatQuestAchieves(resultRewards, False))})
        else:
            template = self.__TEMPLATE.format(self.__NO_REWARDS_LEFT_MSG)
            formatted = g_settings.msgTemplates.format(template)
        return [MessageData(formatted, self._getGuiSettings(message, template))]


class BattleMattersTokenAward(ServiceChannelFormatter):
    __TEMPLATE = bu'BattleMattersTokenAward'

    def format(self, message, *args):
        achievesFormatter = BattleMattersQuestAchievesFormatter()
        achieves = achievesFormatter.formatQuestAchieves(message, asBattleFormatter=False)
        formatted = g_settings.msgTemplates.format(self.__TEMPLATE, {bu'achieves': achieves})
        settings = self._getGuiSettings(message, self.__TEMPLATE)
        return [MessageData(formatted, settings)]


class WinbackSelectableAward(ServiceChannelFormatter):
    __TEMPLATE = bu'WinbackSelectedAward'

    def format(self, message, *args):
        achievesFormatter = WinbackQuestAchievesFormatter()
        achieves = achievesFormatter.formatQuestAchieves(message, asBattleFormatter=False)
        formatted = g_settings.msgTemplates.format(self.__TEMPLATE, {bu'achieves': achieves})
        settings = self._getGuiSettings(message, self.__TEMPLATE)
        return [MessageData(formatted, settings)]


class MapboxSurveyAvailableFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'MapboxSurveyAvailableMessage'
    __STR_PATH = R.strings.messenger.serviceChannelMessages.mapbox

    def format(self, message, *args):
        if not message:
            return [MessageData(None, None)]
        else:
            mapName = message.get(bu'map')
            header = backport.text(self.__STR_PATH.surveyAvailable.header())
            if mapName in ArenaType.g_geometryNamesToIDs:
                arenaType = ArenaType.g_cache[ArenaType.g_geometryNamesToIDs[mapName]]
                text = backport.text(self.__STR_PATH.surveyAvailable.singleMap(), mapName=arenaType.name)
            else:
                text = backport.text(self.__STR_PATH.surveyAvailable.allMaps())
            formatted = g_settings.msgTemplates.format(self.__TEMPLATE, {bu'header': header, 
               bu'text': text}, data={bu'savedData': mapName})
            return [
             MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE, messageSubtype=message.get(bu'msgType')))]


class MapboxRewardReceivedFormatter(ServiceChannelFormatter):
    __mapboxCtrl = dependency.descriptor(IMapboxController)
    __TEMPLATE = bu'MapboxRewardReceivedMessage'
    __STR_PATH = R.strings.messenger.serviceChannelMessages.mapbox

    def format(self, message, *args):
        rewards = message.get(bu'rewards')
        if rewards is None:
            return [MessageData(None, None)]
        else:
            resultRewards = {}
            textItems = []
            battles = message.get(bu'battles')
            if battles is not None:
                textItems.append(backport.text(self.__STR_PATH.progressionStageCompleted(), battles=battles))
            isFinal = message.get(bu'isFinal', False) and battles is not None
            if isFinal:
                textItems.append(backport.text(self.__STR_PATH.progressionFinalRewardReceived()))
            else:
                textItems.append(backport.text(self.__STR_PATH.rewardReceived()))
            rewards = {item[bu'name']: item[bu'value'] for item in formatMapboxRewards(rewards)}
            mergeRewards(resultRewards, rewards)
            textItems.append(LootBoxAchievesFormatter.formatQuestAchieves(resultRewards, False))
            formatted = g_settings.msgTemplates.format(self.__TEMPLATE, {bu'header': (backport.text(self.__STR_PATH.congrats.title())), 
               bu'text': ((bu'<br>').join(textItems))}, data={bu'savedData': {bu'rewards': rewards, bu'battles': battles}})
            return [
             MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE, messageSubtype=message.get(bu'msgType')))]


class TelecomMergeResultsFormatter(WaitItemsSyncFormatter):
    __TEMPLATE = bu'telecomMergeResultsMessage'

    @adisp_async
    @adisp_process
    def format(self, message, callback=None):
        isSynced = yield self._waitForSyncItems()
        data = message.data
        if data and isSynced:
            debitedVehIDs = data.get(bu'debitedVehIDs')
            mergedVehID = data.get(bu'mergedVehID')
            crewVehIDs = data.get(bu'crewVehIDs')
            creditsCompens = data.get(bu'creditsCompens')
            xpCompens = data.get(bu'xpCompens')
            goldCompens = data.get(bu'goldCompens')
            textItems = []
            if mergedVehID:
                mergedVehName = getUserName(vehicles_core.getVehicleType(mergedVehID))
                if debitedVehIDs:
                    debitedVehNames = [getUserName(vehicles_core.getVehicleType(vehCD)) for vehCD in debitedVehIDs]
                    debitedVehNamesStr = backport.text(R.strings.system_messages.telecomMergeResults.body.listSeparator()).join(debitedVehNames)
                    textItems.append(backport.text(R.strings.system_messages.telecomMergeResults.body.accrualMsg(), tanks=debitedVehNamesStr))
                    if len(debitedVehIDs) == 1:
                        textItems.append(backport.text(R.strings.system_messages.telecomMergeResults.body.equipAndStatisticMovedMsg(), mergedTank=mergedVehName))
                    else:
                        textItems.append(backport.text(R.strings.system_messages.telecomMergeResults.body.statisticMovedMsg(), mergedTank=mergedVehName))
                        textItems.append(backport.text(R.strings.system_messages.telecomMergeResults.body.demountMsg()))
                    textItems.append(backport.text(R.strings.system_messages.telecomMergeResults.body.battleQuestsMsg()))
                else:
                    textItems.append(backport.text(R.strings.system_messages.telecomMergeResults.body.statisticMovedMsg(), mergedTank=mergedVehName))
                textItems.append(backport.text(R.strings.system_messages.telecomMergeResults.body.tankXPMsg()))
            if crewVehIDs:
                crewVehNames = [getUserName(vehicles_core.getVehicleType(vehCD)) for vehCD in crewVehIDs]
                crewVehNamesStr = backport.text(R.strings.system_messages.telecomMergeResults.body.listSeparator()).join(crewVehNames)
                textItems.append(backport.text(R.strings.system_messages.telecomMergeResults.body.crewRetrainingMsg(), tanks=crewVehNamesStr))
            if creditsCompens or xpCompens:
                compensationList = []
                if xpCompens:
                    compensationList.append(backport.text(R.strings.system_messages.telecomMergeResults.body.freeXP(), value=text_styles.expText(backport.getIntegralFormat(xpCompens))))
                if creditsCompens:
                    compensationList.append(backport.text(R.strings.system_messages.telecomMergeResults.body.credits(), value=text_styles.credits(backport.getIntegralFormat(creditsCompens))))
                compensationStr = backport.text(R.strings.system_messages.telecomMergeResults.body.conjunction()).join(compensationList)
                textItems.append(backport.text(R.strings.system_messages.telecomMergeResults.body.postprogressionMsg(), compensation=compensationStr))
            if goldCompens:
                textItems.append(backport.text(R.strings.system_messages.telecomMergeResults.body.progressDecalesCompens(), value=goldCompens))
            textItems.append(backport.text(R.strings.system_messages.telecomMergeResults.body.wishMsg()))
            formatted = g_settings.msgTemplates.format(self.__TEMPLATE, {bu'text': ((bu'<br>').join(textItems))})
            callback([MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE))])
        else:
            callback([MessageData(None, None)])
        return


class MentorAssignmentUsedFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'MentorAssignmentSysMessage'
    __messageData = {bu'priority': (NotificationPriorityLevel.HIGH), 
       bu'header': (R.strings.mentoring_license.serviceChannelMessages.TransferXP.header()), 
       bu'icon': bu'MentorLicenceIcon'}

    def format(self, message, *args):
        if not message:
            return [MessageData(None, None)]
        else:
            data = message.data
            messageData = self.__messageData
            if not messageData:
                return [MessageData(None, None)]
            formatted = g_settings.msgTemplates.format(self.__TEMPLATE, {bu'header': (backport.text(messageData[bu'header'])), 
               bu'xp': (getNiceNumberFormat(data[bu'xp'])), 
               bu'xpLost': (backport.text(R.strings.mentoring_license.serviceChannelMessages.TransferXP.lost(), xpLost=getNiceNumberFormat(data[bu'xpLost'])) if data[bu'xpLost'] else bu''), 
               bu'amount': (backport.text(R.strings.mentoring_license.serviceChannelMessages.TransferUsed.body(), amount=data[bu'item']))}, data={bu'icon': (messageData[bu'icon']), 
               bu'savedData': data})
            return [
             MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE, priorityLevel=messageData[bu'priority']))]


class RecertificationResetUsedFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'RecertificationResetUsedSysMessage'
    __messageData = {bu'blanks': {bu'priority': (NotificationPriorityLevel.LOW), 
                    bu'header': (R.strings.recertification_form.serviceChannelMessages.Reset.header()), 
                    bu'currency': (R.strings.recertification_form.serviceChannelMessages.currencyBlanks()), 
                    bu'icon': bu'RecertificationIcon'}}

    def format(self, message, *args):
        if not message:
            return [MessageData(None, None)]
        else:
            data = message.data
            currencyType = data.get(bu'currencyType')
            messageData = self.__messageData.get(currencyType, {})
            if not messageData:
                return [MessageData(None, None)]
            textItems = [backport.text(R.strings.recertification_form.serviceChannelMessages.Reset.body()),
             backport.text(R.strings.recertification_form.serviceChannelMessages.ResetUsed.body(), currency=backport.text(messageData[bu'currency']), count=getNiceNumberFormat(data.get(bu'count')))]
            formatted = g_settings.msgTemplates.format(self.__TEMPLATE, {bu'header': (backport.text(messageData[bu'header'])), 
               bu'text': ((bu'<br>').join(textItems))}, data={bu'icon': (messageData[bu'icon']), 
               bu'savedData': data})
            return [
             MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE, priorityLevel=messageData[bu'priority']))]


class RecertificationResetFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'RecertificationInformationSysMessage'

    def format(self, message, *args):
        if not message:
            return [MessageData(None, None)]
        else:
            text = backport.text(R.strings.recertification_form.serviceChannelMessages.Reset.body())
            formatted = g_settings.msgTemplates.format(self.__TEMPLATE, {bu'text': text})
            return [
             MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE))]


class RecertificationAvailabilityFormatter(ServiceChannelFormatter):
    __messageData = {(SwitchState.INACTIVE.value): {bu'template': bu'RecertificationAvailabilityOffSysMessage', 
                                      bu'header': (R.strings.recertification_form.serviceChannelMessages.Availability.error())}, 
       (SwitchState.ENABLED.value): {bu'template': bu'RecertificationAvailabilityOnSysMessage', 
                                     bu'header': None}}

    def format(self, message, *args):
        if not message:
            return [MessageData(None, None)]
        else:
            data = message.data
            state = data.get(bu'state')
            messageData = self.__messageData.get(state, {})
            if not messageData:
                return [MessageData(None, None)]
            text = backport.text(R.strings.recertification_form.serviceChannelMessages.Availability.dyn(state)())
            header = messageData[bu'header']
            template = messageData[bu'template']
            formatted = g_settings.msgTemplates.format(template, {bu'header': (backport.text(header) if header else bu''), 
               bu'text': text}, data={bu'savedData': state})
            return [
             MessageData(formatted, self._getGuiSettings(message, template))]


class RecertificationFinancialFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'RecertificationFinancialSysMessage'
    __messageData = {bu'buy': bu'loss', 
       bu'sell': bu'profit'}

    def format(self, message, *args):
        if not message:
            return [MessageData(None, None)]
        else:
            data = message.data
            operationType = data.get(bu'operationType')
            operationState = self.__messageData.get(operationType, bu'')
            if not operationState:
                return [MessageData(None, None)]
            header = backport.text(R.strings.recertification_form.serviceChannelMessages.Financial.dyn(operationType)())
            state = backport.text(R.strings.recertification_form.serviceChannelMessages.Financial.dyn(operationState)())
            blanksCount = data.get(bu'blanksCount')
            style = text_styles.credits if operationType == bu'sell' else str
            creditsCount = style(getNiceNumberFormat(data.get(bu'creditsCount')))
            text = backport.text(R.strings.recertification_form.serviceChannelMessages.Financial.text(), blanksCount=blanksCount, state=state, creditsCount=creditsCount)
            formatted = g_settings.msgTemplates.format(self.__TEMPLATE, {bu'header': header, 
               bu'text': text}, data={bu'savedData': data})
            return [
             MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE))]


class Customization2DProgressionChangedFormatter(WaitItemsSyncFormatter):
    __itemsCache = dependency.descriptor(IItemsCache)
    REQUIRED_KEYS = {bu'custType', bu'id', bu'2dProgression'}

    @adisp_async
    @adisp_process
    def format(self, message, callback, *args):
        result = [MessageData(None, None)]
        if not message:
            callback(result)
        isSynced = yield self._waitForSyncItems()
        data = message.data
        if isSynced and data and set(data.keys()) == self.REQUIRED_KEYS:
            style = getCustomizationItem(data[bu'id'], data[bu'custType'])
            progression = data[bu'2dProgression']
            totalItems = deque()
            rProgression = R.strings.messenger.serviceChannelMessages.progression2d
            for group, levels in progression:
                for level in list(OrderedDict.fromkeys(levels)):
                    itemsForLevel = style.descriptor.questsProgression.getUnlocks(group, level)[-1]
                    for itemType, itemIDs in iteritems(itemsForLevel):
                        for itemID in itemIDs:
                            custItem = getCustomizationItem(itemID, CustomizationTypeNames[itemType])
                            _, itemLevel = custItem.getQuestsProgressionInfo()
                            if itemType == CustomizationType.CAMOUFLAGE:
                                totalItems.appendleft((custItem, itemLevel))
                            else:
                                totalItems.append((custItem, itemLevel))

            title = backport.text(rProgression.title(), name=style.userName)
            itemsStrList = [backport.text(rProgression.item(), typeName=backport.text(rProgression.dyn(custItem.itemTypeName)()), name=custItem.userName, level=self.__getLevelText(level)) for custItem, level in islice(totalItems, 0, 3)]
            if len(totalItems) > len(itemsStrList):
                itemsStrList += [backport.text(rProgression.itemCount(), count=len(totalItems) - len(itemsStrList))]
            itemsStr = (bu'<br/>').join(itemsStrList)
            formatted = g_settings.msgTemplates.format(bu'Customization2DProgressionMessage', ctx={bu'title': title, bu'itemsList': itemsStr}, data={bu'savedData': {bu'toStyle': True, bu'styleID': (data[bu'id'])}})
            result = [
             MessageData(formatted, self._getGuiSettings(message, messageType=message.type))]
        callback(result)
        return

    def __getLevelText(self, level):
        if level < 1:
            return bu''
        return backport.text(R.strings.messenger.serviceChannelMessages.progression2d.level(), level=int2roman(level))


class FairplayFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'InformationHeaderSysMessage'

    def format(self, message, *args):
        data = message.data
        LOG_DEBUG_DEV(bu'[ban] FairplayFormatter', data)
        if not data:
            return [MessageData(None, None)]
        else:
            isStarted = data.get(bu'isStarted', False)
            extraData = data.get(bu'extraData', {})
            resrType = data.get(bu'restrType', 0)
            if isStarted:
                return [MessageData(None, None)]
            header, text = self.__getBanStoppedMessage(extraData, resrType)
            if not header and not text:
                return [MessageData(None, None)]
            formatted = g_settings.msgTemplates.format(self.__TEMPLATE, ctx={bu'text': text, bu'header': header})
            return [
             MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE, NotificationPriorityLevel.MEDIUM))]

    def __getBanStoppedMessage(self, extraData, restrType):
        header, text = (None, None)
        if restrType == RESTRICTION_TYPE.ARENA_BAN:
            arenaType = ArenaType.g_cache[extraData.get(bu'arenaTypeID', 0)]
            header = backport.text(R.strings.messenger.serviceChannelMessages.fairplayViolation.title.banRemoved())
            text = backport.text(R.strings.messenger.serviceChannelMessages.fairplayViolation.text.banRemoved(), mode=backport.text(R.strings.arenas.type.dyn(arenaType.gameplayName).name()))
        return (
         header, text)


class IntegratedAuctionLostRateFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'IntegratedAuctionLostErrorSysMessage'
    __AUCTION_MESSAGES = R.strings.messenger.serviceChannelMessages.integratedAuction.lostRate
    __CURRENCY_TO_STYLE = {(Currency.CREDITS): (text_styles.creditsTitle), 
       (Currency.GOLD): (text_styles.goldTitle), 
       (Currency.CRYSTAL): (text_styles.crystalTitle), 
       (CURRENCIES_CONSTANTS.FREE_XP): (text_styles.expTitle)}
    __FREE_XP = bu'free_xp'
    __WGM_CURRENCY_TO_NAME = {__FREE_XP: (CURRENCIES_CONSTANTS.FREE_XP)}

    def format(self, message, *args):
        messageData = message.get(bu'data', {})
        if bu'currency' not in messageData or bu'amount' not in messageData:
            return [MessageData(None, None)]
        else:
            headerStr = backport.text(self.__AUCTION_MESSAGES.header())
            currencyStr = self.__getCurrencyString(str(messageData[bu'currency']), int(messageData[bu'amount']))
            header = text_styles.concatStylesWithSpace(headerStr, currencyStr)
            text = backport.text(self.__AUCTION_MESSAGES.text())
            formatted = g_settings.msgTemplates.format(self.__TEMPLATE, ctx={bu'header': header, bu'text': text})
            return [
             MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE))]

    def __getCurrencyString(self, currency, amount):
        currencyName = self.__WGM_CURRENCY_TO_NAME.get(currency, currency)
        icon = getattr(icons, currencyName + bu'ExtraBig')()
        amountStr = self.__getCurrencyStyle(currency)(getBWFormatter(currency)(amount))
        return text_styles.concatStylesToSingleLine(amountStr, icon)

    def __getCurrencyStyle(self, currencyCode):
        currencyName = self.__WGM_CURRENCY_TO_NAME.get(currencyCode, currencyCode)
        return self.__CURRENCY_TO_STYLE.get(currencyName, getStyle(currencyName))


class CollectionsItemsFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'CollectionItemsSysMessage'
    __collections = dependency.descriptor(ICollectionsSystemController)

    def format(self, message, *args):
        data = message.data
        if not (data and self.__collections.isEnabled()):
            return [MessageData(None, None)]
        else:
            messages = R.strings.collections.notifications
            collectionID = data[bu'collectionId']
            collection = self.__collections.getCollection(collectionID)
            feature = backport.text(messages.feature.dyn(collection.name)())
            season = backport.text(messages.season.dyn(collection.name)())
            title = backport.text(messages.title.collectionName(), feature=feature, season=season)
            rewards = data[bu'items'] if bu'items' in data else data[bu'reward']
            text = backport.text(messages.newItemsReceived.text(), items=CollectionsFormatter.formatQuestAchieves(rewards, False))
            formatted = g_settings.msgTemplates.format(self.__TEMPLATE, ctx={bu'title': title, bu'text': text}, data={bu'savedData': {bu'collectionId': collectionID}})
            return [
             MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE))]


class CollectionsRewardFormatter(ServiceChannelFormatter):
    __MESSAGES = R.strings.collections.notifications
    __ITEMS_TEMPLATE = bu'CollectionItemsSysMessage'
    __REWARD_TEMPLATE = bu'CollectionRewardsSysMessage'
    __collections = dependency.descriptor(ICollectionsSystemController)

    def format(self, message, *args):
        data = message.data
        if not (data and self.__collections.isEnabled()):
            return [MessageData(None, None)]
        else:
            collectionID = data[bu'collectionId']
            collection = self.__collections.getCollection(collectionID)
            feature = backport.text(self.__MESSAGES.feature.dyn(collection.name)())
            season = backport.text(self.__MESSAGES.season.dyn(collection.name)())
            isFinal = data[bu'requiredCount'] == self.__collections.getMaxProgressItemCount(collectionID)
            result = [
             self.__makeMessageData(collectionID, feature, season, isFinal, message)]
            if isFinal:
                result.append(self.__makeFinalMessageData(collectionID, feature, season, message))
            return result

    def __makeMessageData(self, collectionID, feature, season, isFinal, message):
        title = backport.text(self.__MESSAGES.title.collectionName(), feature=feature, season=season)
        text = backport.text(self.__MESSAGES.newRewardsReceived.text(), items=CollectionsFormatter.formatQuestAchieves(deepcopy(message.data[bu'reward']), False))
        template = self.__REWARD_TEMPLATE if isFinal else self.__ITEMS_TEMPLATE
        formatted = g_settings.msgTemplates.format(template, ctx={bu'title': title, bu'text': text}, data={bu'savedData': {bu'collectionId': collectionID, bu'bonuses': [message.data[bu'reward']]}})
        return MessageData(formatted, self._getGuiSettings(message, template, messageType=(isFinal or SYS_MESSAGE_TYPE.collectionsReward.index)() if 1 else None))

    def __makeFinalMessageData(self, collectionID, feature, season, message):
        text = backport.text(self.__MESSAGES.finalReceived.text(), feature=feature, season=season)
        formatted = g_settings.msgTemplates.format(self.__ITEMS_TEMPLATE, ctx={bu'title': (backport.text(self.__MESSAGES.title.congratulation())), bu'text': text}, data={bu'savedData': {bu'collectionId': collectionID}})
        return MessageData(formatted, self._getGuiSettings(message, self.__ITEMS_TEMPLATE, messageType=SYS_MESSAGE_TYPE.collectionsItems.index()))


class AchievementsEarningSMFormatter(ClientSysMessageFormatter):

    def format(self, message, *args):
        header = message.get(bu'header')
        body = message.get(bu'body')
        targetData = message.get(bu'targetData')
        isMultiple = message.get(bu'isMultiple')
        isTrophy = message.get(bu'isTrophy')
        template = bu'achievementEarningMultiple' if isMultiple else bu'achievementEarningSingle'
        formatted = g_settings.msgTemplates.format(template, ctx=self.__getCtx(header, body), data={bu'savedData': {bu'isTrophy': isTrophy, 
                           bu'target': targetData}})
        guiSettings = self._getGuiSettings(message, template)
        return [
         MessageData(formatted, guiSettings)]

    def __getCtx(self, header, body):
        return {bu'title': header, 
           bu'body': body}


class AchievementsSMFormatter(ClientSysMessageFormatter):
    __ACHIEVEMENTS_MESSAGES = R.strings.achievements_page.notifications
    __ACHIEVEMENTS_IMAGES = R.images.gui.maps.icons.achievements

    def format(self, message, *args):
        messageType = message.get(bu'type')
        if messageType is None:
            return
        else:
            rank = message.get(bu'rank')
            subRank = message.get(bu'subRank')
            template = self.__getTemplate(messageType)
            formatted = g_settings.msgTemplates.format(template, self.__getCtx(messageType, rank, subRank), data={bu'linkageData': (self.__getSavedDate(messageType, rank, subRank))})
            guiSettings = self._getGuiSettings(message, template)
            return [
             MessageData(formatted, guiSettings)]

    def __getSavedDate(self, type, rank=None, subRank=None):
        if type == Achievements20SystemMessages.RATING_UPGRADE:
            return {bu'icon': (backport.image(self.__ACHIEVEMENTS_IMAGES.messenger.rating.dyn((bu'rating_{}_{}').format(rank, subRank))())), 
               bu'type': bu'rating'}
        else:
            if type == Achievements20SystemMessages.RATING_COMPLETE:
                return {bu'icon': (backport.image(self.__ACHIEVEMENTS_IMAGES.messenger.rating.dyn((bu'rating_{}_{}').format(rank, subRank))())), 
                   bu'type': bu'rating'}
            if type == Achievements20SystemMessages.EDITING_AVAILABLE:
                return {bu'icon': (backport.image(self.__ACHIEVEMENTS_IMAGES.messenger.editing())), 
                   bu'type': bu'editing'}
            return

    def __getCtx(self, type, rank=None, subRank=None):
        if type == Achievements20SystemMessages.RATING_UPGRADE:
            return {bu'title': (backport.text(self.__ACHIEVEMENTS_MESSAGES.ratingUp.title())), 
               bu'text': (backport.text(self.__ACHIEVEMENTS_MESSAGES.ratingUp.text(), level=self.__getLevel(rank, subRank)))}
        else:
            if type == Achievements20SystemMessages.RATING_COMPLETE:
                return {bu'title': (backport.text(self.__ACHIEVEMENTS_MESSAGES.ratingCalculated.title())), 
                   bu'text': (backport.text(self.__ACHIEVEMENTS_MESSAGES.ratingCalculated.text(), level=self.__getLevel(rank, subRank)))}
            if type == Achievements20SystemMessages.EDITING_AVAILABLE:
                return {bu'title': (backport.text(self.__ACHIEVEMENTS_MESSAGES.editingEnabled.title())), 
                   bu'button': (backport.text(self.__ACHIEVEMENTS_MESSAGES.editingEnabled.button()))}
            return

    def __getTemplate(self, type):
        if type in (Achievements20SystemMessages.RATING_UPGRADE, Achievements20SystemMessages.RATING_COMPLETE):
            return bu'achievementRating'
        else:
            if type == Achievements20SystemMessages.RATING_DOWNGRADE:
                return bu'achievementRatingDowngrade'
            if type == Achievements20SystemMessages.EDITING_AVAILABLE:
                return bu'achievementEditing'
            if type == Achievements20SystemMessages.FIRST_ENTRY:
                return bu'achievementFirstEntry'
            if type == Achievements20SystemMessages.FIRST_ENTRY_WITHOUT_WTR:
                return bu'achievementFirstEntryWithOutWTR'
            return

    def __getLevel(self, rank=None, subRank=None):
        return backport.text(R.strings.achievements_page.tooltips.WTR.rating.levels.dyn((bu'level_{}').format(rank))(), level=int2roman(subRank))


class PrestigeFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'PrestigeLevelUpMessage'
    __LVLUP_MESSAGES = R.strings.messenger.serviceChannelMessages.prestige.lvlUp
    __itemsCache = dependency.descriptor(IItemsCache)

    def format(self, message, *args):
        data = first(message.data.items())
        if not data:
            return [MessageData(None, None)]
        else:
            vehCD, (oldLvl, newLvl) = data
            hasPrestige = hasVehiclePrestige(vehCD)
            if not hasPrestige:
                return [MessageData(None, None)]
            if needShowPrestigeRewardWindow(vehCD, oldLvl, newLvl) or needShowPrestigeMilestonesRewardWindow(vehCD, newLvl):
                return [MessageData(None, None)]
            return [self.__makeMessageData(message, vehCD, newLvl)]

    def __makeMessageData(self, message, vehCD, lvl):
        vehicle = self.__itemsCache.items.getItemByCD(vehCD)
        title = backport.text(self.__LVLUP_MESSAGES.title())
        text = backport.text(self.__LVLUP_MESSAGES.text(), vehName=vehicle.userName)
        gradeType, grade = mapGradeIDToUI(getCurrentGrade(lvl, vehCD))
        formatted = g_settings.msgTemplates.format(self.__TEMPLATE, ctx={bu'title': title, bu'text': text}, data={bu'savedData': {bu'vehCD': vehCD}, bu'linkageData': {bu'type': (gradeType.value), bu'grade': grade, bu'lvl': lvl}})
        return MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE, messageType=message.type))


class CrewBooksConversionFormatter(WaitItemsSyncFormatter, BaseBookConvertingFormatter):
    __TEMPLATE = bu'CrewBooksConversionMessage'
    __itemsCache = dependency.descriptor(IItemsCache)

    @adisp_async
    @adisp_process
    def format(self, message, callback):
        result = [MessageData(None, None)]
        isSynced = yield self._waitForSyncItems()
        if isSynced:
            crewAccountController = BigWorld.player().crewAccountController
            crewBooks = crewAccountController.getSkillsCrewBooksConversion()
            if crewBooks:
                result = [
                 self.__makeMessageData(message, crewBooks)]
        callback(result)
        return

    def __makeMessageData(self, message, crewBooks):
        self.setCrewBooks(crewBooks, self.__itemsCache)
        self.sortCrewBooks(key=(lambda item: (item[bu'nation'], -item[bu'xp'])))
        text = self.getTextMessage(R.strings.system_messages.conversionPerks.header(), bu'x')
        formatted = g_settings.msgTemplates.format(self.__TEMPLATE, ctx={bu'header': (backport.text(R.strings.system_messages.conversion.title())), 
           bu'text': text})
        return MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE, messageType=message.type))


class PostProgressionUnlockedFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'PostProgressionUnlocked'
    __MESSAGES_TEXT = R.strings.messenger.serviceChannelMessages.postProgression.unlocked

    def format(self, message, *args):
        return [
         self.__makeMessageData(message)]

    def __makeMessageData(self, message):
        formatted = g_settings.msgTemplates.format(self.__TEMPLATE, ctx={bu'header': (backport.text(self.__MESSAGES_TEXT.header())), bu'text': (backport.text(self.__MESSAGES_TEXT.text()))}, data={bu'linkageData': {bu'canClaimReward': False}})
        return MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE, messageType=message.type))


class PostProgressionCompletedFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'PostProgressionCompleted'
    __MESSAGES_TEXT = R.strings.messenger.serviceChannelMessages.postProgression.completed

    def format(self, message, *args):
        return [
         self.__makeMessageData(message)]

    def __makeMessageData(self, message):
        formatted = g_settings.msgTemplates.format(self.__TEMPLATE, ctx={bu'header': (backport.text(self.__MESSAGES_TEXT.header()))}, data={bu'linkageData': {bu'canClaimReward': True}})
        return MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE, messageType=message.type))


class SkillsCrewBoostersConversionFormatter(WaitItemsSyncFormatter, ServiceChannelFormatter):
    __TEMPLATE = bu'SkillsCrewBoostersConversion'
    __MESSAGES_TEXT = R.strings.system_messages.skillsCrewBoostersConversion

    @adisp_async
    @adisp_process
    def format(self, message, callback):
        result = [MessageData(None, None)]
        isSynced = yield self._waitForSyncItems()
        if isSynced:
            result = [
             self.__makeMessageData(message)]
        callback(result)
        return

    def __makeMessageData(self, message):
        itemsData = []
        equipmentsReplaced = message.data.get(bu'equipmentsReplaced')
        for equipments in equipmentsReplaced:
            oldEq = vehicles_core.getItemByCompactDescr(equipments.get(bu'oldEqCD'))
            newEq = vehicles_core.getItemByCompactDescr(equipments.get(bu'newEqCD'))
            itemsData.append({bu'oldName': (backport.text(R.strings.artefacts.dyn(oldEq.name).name())), bu'newName': (backport.text(R.strings.artefacts.dyn(newEq.name).name())), 
               bu'amount': (equipments.get(bu'count'))})

        formatedDate = str(time.strftime(bu'%d.%m.%Y %H:%M:%S', time.localtime(time.time())))
        items = (bu', ').join(backport.text(self.__MESSAGES_TEXT.item()).format(oldName=item.get(bu'oldName'), newName=item.get(bu'newName'), amount=item.get(bu'amount')) for item in itemsData)
        text = backport.text(self.__MESSAGES_TEXT.text(), date=formatedDate, items=items)
        formatted = g_settings.msgTemplates.format(self.__TEMPLATE, ctx={bu'text': text})
        return MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE, messageType=message.type))


class ExternalVehicleRentFormatter(ServiceChannelFormatter):

    def __init__(self, isStarted=False):
        self.template = bu'ExternalVehicleRentStartedMessage' if isStarted else bu'ExternalVehicleRentExpiredMessage'
        return

    def format(self, message, *args):
        if not message.data:
            return []
        else:
            vehCD = message.data.get(bu'vehCD', None)
            vehicleName = bu''
            if vehCD:
                vehicleName = getUserName(getVehicleType(vehCD))
            partnerCode = message.data.get(bu'partnerCode', None)
            reasonText = R.strings.messenger.serviceChannelMessages.externalVehicleRent.expired.dyn((bu'reason_{}').format(partnerCode))
            if not reasonText.isValid():
                partnerCode = bu'default'
                reasonText = R.strings.messenger.serviceChannelMessages.externalVehicleRent.expired.dyn((bu'reason_{}').format(partnerCode))
            formatted = g_settings.msgTemplates.format(self.template, ctx={bu'vehicleName': vehicleName, 
               bu'reason': (backport.text(reasonText()))}, data={bu'bgIcon': {None: ((bu'bg_{}_subs').format(partnerCode))}})
            return [
             MessageData(formatted, self._getGuiSettings(message, self.template))]


class GFSMFormatter(ClientSysMessageFormatter):

    def format(self, message, *args):
        data = message.get(bu'data')
        template = message.get(bu'template')
        notificationGuiSettings = message.get(bu'notificationGuiSettings', {})
        formatted = g_settings.msgTemplates.format(template, data={bu'linkageData': data})
        guiSettings = self._getGuiSettings(message, template, priorityLevel=data.get(bu'priority'))
        for key, value in notificationGuiSettings.items():
            setattr(guiSettings, key, value)

        return [MessageData(formatted, guiSettings)]


class ResourceWellOperationFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'ResourceWellOperationMessage'
    __RESOURCE_WELL_MESSAGES = R.strings.messenger.serviceChannelMessages.resourceWell
    __BULLET = bu'\u'
    __NONE_NATION_NAME = bu'intelligence'
    __NO_NATION_INDEX = 0
    __NATIONS_ORDER = {name: idx for idx, name in enumerate(GUI_NATIONS, 1)}
    __NATIONS_ORDER[__NONE_NATION_NAME] = __NO_NATION_INDEX
    __CURRENCY_ORDER = {name: idx for idx, name in enumerate(Currency.GUI_ALL + (CURRENCIES_CONSTANTS.FREE_XP,))}
    __FULL_PROGRESS = 100.0

    def format(self, message, *args):
        data = message.data
        if bu'type' not in data or bu'data' not in data:
            return [MessageData(None, None)]
        else:
            operationType = data[bu'type']
            title = backport.text(self.__RESOURCE_WELL_MESSAGES.dyn(operationType).title())
            text = backport.text(self.__RESOURCE_WELL_MESSAGES.dyn(operationType).text())
            resources = self.__formatResources(data[bu'data'])
            if not resources:
                return [MessageData(None, None)]
            additionalText = bu''
            progress = data.get(bu'progress')
            if progress is not None and operationType == bu'put':
                additionalText = backport.text(self.__RESOURCE_WELL_MESSAGES.progress(), progress=progress) + backport.text(R.strings.common.common.percent())
            ctx = {bu'resources': (self.__BULLET + resources), 
               bu'title': title, 
               bu'text': text, 
               bu'additionalText': additionalText}
            formatted = g_settings.msgTemplates.format(self.__TEMPLATE, ctx=ctx)
            return [
             MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE))]

    def __formatResources(self, resources):
        resourceStrings = []
        if bu'currency' in resources:
            resourceStrings.extend(self.__formatCurrencies(resources[bu'currency']))
        if bu'blueprints' in resources:
            resourceStrings.append(self.__formatBlueprints(resources[bu'blueprints']))
        return (backport.text(self.__RESOURCE_WELL_MESSAGES.breakLine()) + self.__BULLET).join(resourceStrings)

    def __formatBlueprints(self, blueprintResources):
        blueprints = []
        for fragmentCD, count in iteritems(blueprintResources):
            fragmentType = getFragmentType(fragmentCD)
            if fragmentType == BlueprintTypes.INTELLIGENCE_DATA:
                blueprints.append((self.__NONE_NATION_NAME, count))
            elif fragmentType == BlueprintTypes.NATIONAL:
                blueprints.append((nations.MAP.get(getFragmentNationID(fragmentCD), nations.NONE_INDEX), count))

        blueprints.sort(key=(lambda x: self.__NATIONS_ORDER.get(x[0])))
        blueprintStrings = []
        for nation, count in blueprints:
            nationStr = backport.text(R.strings.blueprints.nations.dyn(nation, self.__RESOURCE_WELL_MESSAGES.intelligence)())
            blueprintStrings.append(nationStr + self.__formatBlueprintCount(count))

        return backport.text(self.__RESOURCE_WELL_MESSAGES.blueprints()) + (bu', ').join(blueprintStrings)

    def __formatCurrencies(self, currencyResources):
        currencies = sorted(currencyResources.items(), key=(lambda x: self.__CURRENCY_ORDER.get(x[0])))
        return [backport.text(self.__RESOURCE_WELL_MESSAGES.dyn(name)(), count=self.__formatCurrencyCount(name, count)) for name, count in currencies]

    def __formatCurrencyCount(self, currencyName, count):
        style = getStyle(currencyName) if currencyName in Currency.ALL else text_styles.crystal
        return style(backport.getIntegralFormat(abs(count)))

    def __formatBlueprintCount(self, count):
        countStr = backport.getIntegralFormat(abs(count))
        return text_styles.crystal(backport.text(self.__RESOURCE_WELL_MESSAGES.blueprintCount(), count=countStr))


class PMCompletionFormatter(QuestAchievesFormatter):
    _BULLET = bu'\u'
    __TANKMAN_BONUS_NAME = bu'tmanToken'

    @classmethod
    def formatQuestAchieves(cls, data, asBattleFormatter, processCustomizations=True, processTokens=True):
        extractLockedStyle(data)
        result = cls.getFormattedAchieves(data, asBattleFormatter, processCustomizations, processTokens)
        if result:
            result = [(bu'{} {}').format(cls._BULLET, s[len(cls._SEPARATOR):] if s.startswith(cls._SEPARATOR) else s) for s in result]
            return cls._SEPARATOR.join(result)
        else:
            return

    @classmethod
    def _processTokens(cls, data):
        result = []
        for tokenName in data.get(cls.__TANKMAN_BONUS_NAME, {}):
            tankmanTokenResult = _processTankmanToken(tokenName)
            if tankmanTokenResult:
                result.append(tankmanTokenResult)

        if result:
            return (bu'{}{}').format(cls._SEPARATOR, cls._BULLET).join(result)
        return bu''


class ChallengesAchievesFormatter(QuestAchievesFormatter):

    @classmethod
    def _processTokens(cls, data):
        result = []
        for token in data.get(bu'tokens', {}):
            tankmanTokenResult = _processTankmanToken(token)
            if tankmanTokenResult:
                result.append(tankmanTokenResult)

        return cls._SEPARATOR.join(result)


class PrestigeMilestoneRewardFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'PrestigeMilestoneRewardMessage'
    __MESSAGES = R.strings.messenger.serviceChannelMessages.prestigeMilestone

    def format(self, message, *args):
        title = backport.text(self.__MESSAGES.title())
        level = message.data.get(bu'level')
        reward = message.data.get(bu'reward', {})
        custType = reward.get(bu'custType')
        custID = reward.get(bu'id')
        item = getCustomizationItem(custID, custType)
        itemTypeID = getItemTypeID(custType)
        custItemType = self.__getTextInfoByItemTypeID(itemTypeID)
        if custItemType is None:
            LOG_ERROR(bu'Unsupported customization item type', custType)
        text = backport.text(self.__MESSAGES.text(), lvl=level, typeReward=custItemType, rewardName=item.userName)
        formatted = g_settings.msgTemplates.format(self.__TEMPLATE, ctx={bu'text': text, bu'title': title})
        return [
         MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE, messageType=message.type))]

    @staticmethod
    def __getTextInfoByItemTypeID(itemTypeID):
        rewardTypeTitle = R.strings.veh_skill_tree.vanity.rewardType.title
        if itemTypeID == GUI_ITEM_TYPE.STYLE:
            return backport.text(rewardTypeTitle.style())
        else:
            if itemTypeID == GUI_ITEM_TYPE.STAT_TRACKER:
                return backport.text(rewardTypeTitle.stattracker())
            if itemTypeID == GUI_ITEM_TYPE.ATTACHMENT:
                return backport.text(rewardTypeTitle.attachment())
            return


class PrestigeMilestoneErrorFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'ErrorSysMessage'
    __MESSAGES = R.strings.messenger.serviceChannelMessages.prestigeMilestone

    def format(self, message, *args):
        text = backport.text(self.__MESSAGES.error())
        formatted = g_settings.msgTemplates.format(self.__TEMPLATE, ctx={bu'text': text})
        return [
         MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE, messageType=message.type))]


class PetSystemPetAddedFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'PetSystemPetAddedMessage'

    def format(self, message, *args):
        from gui.pet_system.pet_item_helper import PetItem
        data = message.data
        petID = data.get(bu'petID')
        petMsg = R.strings.pet_system
        petAddedMsg = petMsg.message.petAdded
        ctx = {bu'header': (backport.text(petAddedMsg.header(), petType=backport.text(petMsg.petType.dyn(PetItem.getPetType(petID))()))), 
           bu'text': (backport.text(petAddedMsg.text(), petBreed=backport.text(petMsg.breedName.dyn(PetItem.getPetBreed(petID))())))}
        formatted = g_settings.msgTemplates.format(self.__TEMPLATE, ctx, data={})
        settings = self._getGuiSettings(message, self.__TEMPLATE, messageType=message.type)
        return [
         MessageData(formatted, settings)]


class PetSystemSynergyLevelUpFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'PetSystemSynergyLevelUpMessage'

    def format(self, message, *args):
        from gui.pet_system.pet_item_helper import PetItem
        data = message.data
        petID = data.get(bu'petID')
        petSynergyMsg = R.strings.pet_system.message.synergyLevelUp
        ctx = {bu'header': (backport.text(petSynergyMsg.header(), petName=PetItem.getPetName(PetItem.getCurrentNameId(petID)))), 
           bu'text': (backport.text(petSynergyMsg.text()))}
        formatted = g_settings.msgTemplates.format(self.__TEMPLATE, ctx)
        settings = self._getGuiSettings(message, self.__TEMPLATE)
        return [
         MessageData(formatted, settings)]


class PetSystemSynergyMaxLevelFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'PetSystemSynergyMaxLevelMessage'

    def format(self, message, *args):
        from gui.pet_system.pet_item_helper import PetItem
        data = message.data
        petID = data.get(bu'petID')
        petSynergyMsg = R.strings.pet_system.message.synergyMaxLevel
        petName = PetItem.getPetName(PetItem.getCurrentNameId(petID))
        ctx = {bu'header': (backport.text(petSynergyMsg.header(), petName=petName)), 
           bu'text': (backport.text(petSynergyMsg.text()))}
        formatted = g_settings.msgTemplates.format(self.__TEMPLATE, ctx)
        settings = self._getGuiSettings(message, self.__TEMPLATE)
        return [
         MessageData(formatted, settings)]


class PetSystemPetPurchaseFormatter(ServiceChannelFormatter):
    __TEMPLATE_GOLD = bu'PurchaseForGoldSysMessage'
    __TEMPLATE_CREDITS = bu'PurchaseForCreditsSysMessage'

    def format(self, message, *args):
        data = message.data
        petID = data.get(bu'petID')
        price = data.get(bu'price', {})
        template = self.__TEMPLATE_CREDITS if Currency.CREDITS in price else self.__TEMPLATE_GOLD
        from gui.pet_system.pet_item_helper import PetItem
        petName = PetItem.getPetName(PetItem.getDefaultNameId(petID))
        msg = shared_fmts.formatPrice(price, useStyle=True)
        ctx = {bu'text': (backport.text(R.strings.pet_system.message.petBuy.success(), petName=petName, price=msg))}
        formatted = g_settings.msgTemplates.format(template, ctx)
        settings = self._getGuiSettings(message, template)
        return [
         MessageData(formatted, settings)]


class PetSystemEventCreditsReceivedFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'PetSystemEventsCreditsReceived'

    def format(self, message, *args):
        credits = message.get(bu'amount', None)
        if not credits:
            return [MessageData(None, None)]
        else:
            rStr = R.strings.messenger.serviceChannelMessages.petSystem.events
            ctx = {bu'header': (backport.text(rStr.financial_transaction())), 
               bu'date': (backport.text(rStr.date(), date=getShortDateTimeFormat(time_utils.getCurrentTimestamp()))), 
               bu'text': (backport.text(rStr.creditsReceived(), credits=credits))}
            formatted = g_settings.msgTemplates.format(self.__TEMPLATE, ctx)
            settings = self._getGuiSettings(message, self.__TEMPLATE)
            return [
             MessageData(formatted, settings)]


class PetSystemEventItemsReceivedFormatter(ServiceChannelFormatter):
    __TEMPLATE = bu'PetSystemEventsItemsReceived'

    def format(self, message, *args):
        item = message.get(bu'item', None)
        if not item:
            return [MessageData(None, None)]
        else:
            rStr = R.strings.messenger.serviceChannelMessages.petSystem.events
            ctx = {bu'header': (backport.text(rStr.receipt())), 
               bu'date': (backport.text(rStr.date(), date=getShortDateTimeFormat(time_utils.getCurrentTimestamp()))), 
               bu'text': (backport.text(rStr.itemsReceived(), item=item))}
            formatted = g_settings.msgTemplates.format(self.__TEMPLATE, ctx)
            settings = self._getGuiSettings(message, self.__TEMPLATE)
            return [
             MessageData(formatted, settings)]


class Collector20RewardReceivedFormatter(ServiceChannelFormatter):
    __itemsCache = dependency.descriptor(IItemsCache)
    __TEMPLATE = bu'Collector20RewardReceivedMessage'
    __LINE_SPACER = bu'<br/><font size="6"> </font></br>'
    __locale = R.strings.messenger.serviceChannelMessages.collector20

    def format(self, message, *args):
        if not args:
            return [MessageData(None, None)]
        else:
            data = args[0]
            res = self.__formatAchievements(data)
            if not res:
                return [MessageData(None, None)]
            message = [res]
            formatted = g_settings.msgTemplates.format(self.__TEMPLATE, ctx={bu'message': (self.__formatLines(message))})
            return [MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE))]

    def __formatAchievements(self, data):
        achievements = []
        badges = []
        badgesCache = self.__itemsCache.items.getBadges()
        for block, name in data:
            if block == BADGES_BLOCK:
                badge = badgesCache[name]
                badgeName = badge.getUserName()
                badgeType = self.__locale.stripe() if badge.isSuffixLayout() else self.__locale.badge()
                badges.append(backport.text(badgeType, element_name=badgeName))
            else:
                achieve = getAchievementFactory((block, name)).create()
                if achieve is not None:
                    achievements.append(backport.text(self.__locale.medal(), element_name=achieve.getUserName()))

        return self.__formatLines(badges + achievements)

    def __formatLines(self, lines):
        return self.__LINE_SPACER.join(lines)


class PiggyBankCreditsFullFormatter(ServiceChannelFormatter):
    __lobbyContext = dependency.descriptor(ILobbyContext)
    __TEMPLATE = bu'PiggyBankCreditsFullMessage'
    __TIME_LEFT = R.strings.premacc.piggyBankCard.timeLeft

    def format(self, message, *args):
        config = self.__lobbyContext.getServerSettings().getPiggyBankConfig()
        timeLeft = getTillTimeByResource(getDeltaTimeHelper(config, message.data), self.__TIME_LEFT)
        formatted = g_settings.msgTemplates.format(self.__TEMPLATE, ctx={bu'timeValue': timeLeft})
        return [
         MessageData(formatted, self._getGuiSettings(message, self.__TEMPLATE))]


class FreeXPReserveSwitchFormatter(ServiceChannelFormatter):

    def format(self, template, *args):
        if template:
            formatted = g_settings.msgTemplates.format(template)
            return [
             MessageData(formatted, self._getGuiSettings(None, template))]
        else:
            return []
