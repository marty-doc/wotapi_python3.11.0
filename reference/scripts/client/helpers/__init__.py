# Source Generated with Decompyle++
# File: __init__.pyc (Python 2.7)

from __future__ import absolute_import
import os
import enum
from past.builtins import unicode
from future.utils import viewitems
import BigWorld
import ResMgr
import constants
from aih_constants import CTRL_MODE_NAME, CTRL_MODES
from debug_utils import LOG_CURRENT_EXCEPTION
from helpers import i18n
from math_common import round_py2_style_int
from soft_exception import SoftException
from external_strings_utils import unicode_from_utf8
VERSION_FILE_PATH = '../version.xml'
_CLIENT_VERSION = None
LOC_VERSION_FILE_PATH = '../loc_version.xml'

def gEffectsDisabled():
    return False


def isPlayerAccount():
    return hasattr(BigWorld.player(), 'databaseID')


def isPlayerAvatar():
    return hasattr(BigWorld.player(), 'arena')


def isPlayerExist():
    return hasattr(BigWorld, 'player')


def getLanguageCode():
    if i18n.doesTextExist('#settings:LANGUAGE_CODE'):
        return i18n.makeString('#settings:LANGUAGE_CODE')


def getClientLanguage():
    lng = constants.DEFAULT_LANGUAGE
    
    try:
        lng = getLanguageCode()
        if lng is None:
            lng = constants.DEFAULT_LANGUAGE
    except Exception:
        LOG_CURRENT_EXCEPTION()

    return lng


def getClientOverride():
    if constants.IS_CHINA:
        return 'CN'
    if None() == 'ko':
        return 'KR'


def getLocalizedData(dataDict, key, defVal = ''):
    resVal = defVal
    if dataDict:
        lng = getClientLanguage()
        localesDict = dataDict.get(key, { })
        if localesDict:
            if lng in localesDict:
                resVal = localesDict[lng]
            elif constants.DEFAULT_LANGUAGE in localesDict:
                resVal = localesDict[constants.DEFAULT_LANGUAGE]
            else:
                resVal = localesDict.items()[0][1]
        
    return resVal


def int2roman(number):
    numerals = {
        1: 'I',
        4: 'IV',
        5: 'V',
        9: 'IX',
        10: 'X',
        40: 'XL',
        50: 'L',
        90: 'XC',
        100: 'C',
        400: 'CD',
        500: 'D',
        900: 'CM',
        1000: 'M' }
    result = ''
    for (value, numeral) in sorted(numerals.items(), reverse = True):
        while number >= value:
            result += numeral
            number -= value
    
    return result


def getClientVersion(force = True):
    global _CLIENT_VERSION
    if _CLIENT_VERSION is None or force:
        sec = ResMgr.openSection(VERSION_FILE_PATH)
        if sec is None:
            _CLIENT_VERSION = ''
        else:
            _CLIENT_VERSION = sec.readString('version')
    return _CLIENT_VERSION


def getShortClientVersion():
    sec = ResMgr.openSection(VERSION_FILE_PATH)
    if sec is None:
        return ''
    return None.readString('version').split('#')[0]


def getFullClientVersion():
    sec = ResMgr.openSection(VERSION_FILE_PATH)
    if sec is None:
        return ''
    version = None.makeString(sec.readString('appname')) + ' ' + sec.readString('version')
    return version


def newFakeModel():
    return BigWorld.Model('')

_g_alphabetOrderExcept = {
    1105: 1077.5,
    1025: 1045.5,
    197: 196,
    196: 197,
    229: 228,
    228: 229,
    1030: 1048,
    1110: 1080,
    1028: 1045.5,
    1108: 1077.5 }

def _getSymOrderIdx(symbol):
    if not isinstance(symbol, unicode):
        raise SoftException('')
    symIdx = ord(symbol)
    return _g_alphabetOrderExcept.get(symIdx, symIdx)


def strcmp(word1, word2):
    if not isinstance(word1, unicode):
        raise SoftException('First argument should be unicode')
    if not isinstance(word2, unicode):
        raise SoftException('Second argument should be unicode')
    for (sym1, sym2) in zip(word1, word2):
        if sym1 != sym2:
            return round_py2_style_int(_getSymOrderIdx(sym1) - _getSymOrderIdx(sym2))
    
    return len(word1) - len(word2)


def setHangarVisibility(isVisible):
    BigWorld.worldDrawEnabled(isVisible)


def getHelperServicesConfig(manager):
    StatisticsCollector = StatisticsCollector
    import helpers.statistics
    getPublishPlatform = getPublishPlatform
    import helpers.platform
    IStatisticsCollector = IStatisticsCollector
    import skeletons.helpers.statistics
    IPublishPlatform = IPublishPlatform
    import skeletons.helpers.platform
    collector = StatisticsCollector()
    collector.init()
    manager.addInstance(IStatisticsCollector, collector, finalizer = 'fini')
    platform = getPublishPlatform()
    platform.init()
    manager.addInstance(IPublishPlatform, platform, finalizer = 'fini')


def isShowingKillCam():
    DeathCamEvent = DeathCamEvent
    import gui.shared.events
    inputHandler = BigWorld.player().inputHandler
    if inputHandler or inputHandler.ctrlModeName == CTRL_MODE_NAME.KILL_CAM:
        return inputHandler.ctrl.killCamState in DeathCamEvent.SIMULATION_INCL_FADES
    return inputHandler.ctrlModeName == CTRL_MODE_NAME.KILL_CAM


def getVisibilityControllerMask(controlModes):
    visibilityMask = 0
    for (index, mode) in enumerate(CTRL_MODES):
        if controlModes.get(mode, True):
            visibilityMask += 1 << index
            continue
    return visibilityMask


class ReferralButtonHandler(object):
    
    def invoke(cls, **kwargs):
        showReferralProgramWindow = showReferralProgramWindow
        import gui.shared.event_dispatcher
        getReferralProgramURL = getReferralProgramURL
        import gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers
        value = kwargs.get('value')
        if isinstance(value, dict):
            pass
        url = None
        url = getReferralProgramURL() + url
        showReferralProgramWindow(url)

    invoke = classmethod(invoke)


class ClanQuestButtonHandler(object):
    
    def invoke(cls, **kwargs):
        showClanSupplyView = showClanSupplyView
        import gui.impl.lobby.clan_supply.clan_supply_helpers
        showClanSupplyView(tabId = 1)

    invoke = classmethod(invoke)


class ClanSupplyQuestButtonHandler(object):
    
    def invoke(cls, **kwargs):
        showClanSupplyView = showClanSupplyView
        import gui.impl.lobby.clan_supply.clan_supply_helpers
        ClanSupplyLogKeys = ClanSupplyLogKeys
        import uilogging.clan_supply.constants
        showClanSupplyView(tabId = 1, parentScreenLog = ClanSupplyLogKeys.NOTIFICATION)

    invoke = classmethod(invoke)


def unicodeToStr(data):
    if isinstance(data, unicode):
        return data.encode('utf-8')
    if None(data, list):
        continue
        return [ unicodeToStr(el) for el in data ]
    if None(data, dict):
        res = { }
        for (k, v) in viewitems(data):
            res[unicodeToStr(k)] = unicodeToStr(v)
        
        return res


def getPreferencesDirPath():
    (_, prefsPath) = unicode_from_utf8(BigWorld.wg_getPreferencesFilePath())
    return os.path.dirname(prefsPath)


class ExitCode(enum.IntEnum):
    SUCCESS = 0
    FAILED = 1


