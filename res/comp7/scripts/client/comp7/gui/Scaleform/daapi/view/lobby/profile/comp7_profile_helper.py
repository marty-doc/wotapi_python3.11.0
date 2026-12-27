# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/profile/comp7_profile_helper.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.lobby.profile.ProfileSection import DropdownData
COMP7_SEASON_NUMBERS = (1, )
COMP7_ARCHIVE_NAMES = ('Griffin', 'Pegasus', 'Manticore', 'Dragon')
COMP7_ARCHIVE_DROPDOWN_KEY_PREFIX = 'comp7_archive_'
COMP7_SEASON_DROPDOWN_KEY_PREFIX = 'comp7_season_'

def isComp7Archive(battleType):
    return battleType.startswith(COMP7_ARCHIVE_DROPDOWN_KEY_PREFIX)


def isComp7Season(battleType):
    return battleType.startswith(COMP7_SEASON_DROPDOWN_KEY_PREFIX)


def getArchiveName(battleType):
    _, __, archiveName = battleType.rpartition(COMP7_ARCHIVE_DROPDOWN_KEY_PREFIX)
    return archiveName


def getSeasonName(battleType):
    _, __, seasonName = battleType.rpartition(COMP7_SEASON_DROPDOWN_KEY_PREFIX)
    return seasonName


def getDropdownKeyByArchiveName(archiveName):
    return ('{}{}').format(COMP7_ARCHIVE_DROPDOWN_KEY_PREFIX, archiveName)


def getDropdownKeyBySeason(season):
    return ('{}{}').format(COMP7_SEASON_DROPDOWN_KEY_PREFIX, season)


def getBattleHandlers():
    result = {}
    for archiveName in COMP7_ARCHIVE_NAMES:
        dropdownKey = getDropdownKeyByArchiveName(archiveName)
        result[dropdownKey] = DropdownData(False, 'getComp7Stats', {'archive': archiveName})

    for season in COMP7_SEASON_NUMBERS:
        dropdownKey = getDropdownKeyBySeason(season)
        result[dropdownKey] = DropdownData(False, 'getComp7Stats', {'season': season})

    return result
