# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/impl/lobby/br_helpers/account_settings.py
from __future__ import absolute_import
from account_helpers import AccountSettings
from account_helpers.AccountSettings import BR_UI_SECTION, BR_PROGRESSION_SEEN_QUESTS

def getLastSeenQuestData(questID):
    settings = AccountSettings.getUIFlag(BR_UI_SECTION)
    settings.setdefault(BR_PROGRESSION_SEEN_QUESTS, {}).setdefault(questID, (0, True))
    return settings[BR_PROGRESSION_SEEN_QUESTS][questID]


def setLastSeenQuestData(questID, questData):
    settings = AccountSettings.getUIFlag(BR_UI_SECTION)
    settings.setdefault(BR_PROGRESSION_SEEN_QUESTS, {})
    settings[BR_PROGRESSION_SEEN_QUESTS][questID] = questData
    AccountSettings.setUIFlag(BR_UI_SECTION, settings)
    return
