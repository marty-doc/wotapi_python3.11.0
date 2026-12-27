# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch_progression/scripts/client/GrinchProgressionPersonality.py
from __future__ import absolute_import
from grinch_progression import initProgression
from GrinchProgressionAccountSettings import ACCOUNT_DEFAULT_SETTINGS
from account_helpers import AccountSettings
from account_helpers.AccountSettings import KEY_SETTINGS
from constants_utils import addBattleProgressCategory
from grinch_progression_common.grinch_progression_constants import BATTLE_PROGRESS_CATEGORY
from grinch_progression.account_helpers.account_settings import extendAccountSettings

def preInit():
    addBattleProgressCategory(BATTLE_PROGRESS_CATEGORY, __name__)
    initProgression()
    return


def init():
    extendAccountSettings()
    AccountSettings.overrideDefaultSettings(KEY_SETTINGS, ACCOUNT_DEFAULT_SETTINGS)
    return


def start():
    return


def fini():
    return
