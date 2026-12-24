# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/account_helpers/account_settings.py
from __future__ import absolute_import
from account_helpers import AccountSettings
from account_helpers.AccountSettings import KEY_SETTINGS

class _AccountSettingsKeys(object):
    GRINCH_KEY = 'grinch_keys'
    GRINCH_CURRENT_VEHICLE = 'grinch_current_vehicle'
    GRINCH_EVENT_START_NOTIFICATION_SHOWN = 'grinch_event_start_notification_shown'
    GRINCH_EVENT_END_NOTIFICATION_SHOWN = 'grinch_event_end_notification_shown'
    GRINCH_FINISHED_NOTIFICATION_SHOWN = 'grinch_finished_notification_shown'


ACCOUNT_DEFAULT_SETTINGS = {(_AccountSettingsKeys.GRINCH_KEY): {(_AccountSettingsKeys.GRINCH_CURRENT_VEHICLE): 0, 
                                       (_AccountSettingsKeys.GRINCH_EVENT_START_NOTIFICATION_SHOWN): False, 
                                       (_AccountSettingsKeys.GRINCH_EVENT_END_NOTIFICATION_SHOWN): False, 
                                       (_AccountSettingsKeys.GRINCH_FINISHED_NOTIFICATION_SHOWN): False}}

def extendAccountSettings():
    AccountSettings.overrideDefaultSettings(KEY_SETTINGS, ACCOUNT_DEFAULT_SETTINGS)
    return


def getSettings(name):
    settings = AccountSettings.getSettings(_AccountSettingsKeys.GRINCH_KEY)
    return settings.get(name, ACCOUNT_DEFAULT_SETTINGS[_AccountSettingsKeys.GRINCH_KEY].get(name))


def setSettings(name, value):
    settings = AccountSettings.getSettings(_AccountSettingsKeys.GRINCH_KEY)
    settings[name] = value
    AccountSettings.setSettings(_AccountSettingsKeys.GRINCH_KEY, settings)
    return


def saveCurrentGrinchVehicle(vehID):
    setSettings(_AccountSettingsKeys.GRINCH_CURRENT_VEHICLE, vehID)
    return


def readCurrentGrinchVehicle():
    return getSettings(_AccountSettingsKeys.GRINCH_CURRENT_VEHICLE)


def setStartEventNotificationShown(value):
    setSettings(_AccountSettingsKeys.GRINCH_EVENT_START_NOTIFICATION_SHOWN, value)
    return


def isStartEventNotificationShown():
    return getSettings(_AccountSettingsKeys.GRINCH_EVENT_START_NOTIFICATION_SHOWN)


def setEndedEventNotificationShown(value):
    setSettings(_AccountSettingsKeys.GRINCH_EVENT_END_NOTIFICATION_SHOWN, value)
    return


def isEndedEventNotificationShown():
    return getSettings(_AccountSettingsKeys.GRINCH_EVENT_END_NOTIFICATION_SHOWN)


def setFinishedNotificationShown():
    setSettings(_AccountSettingsKeys.GRINCH_FINISHED_NOTIFICATION_SHOWN, True)
    return


def isFinishedNotificationShown():
    return getSettings(_AccountSettingsKeys.GRINCH_FINISHED_NOTIFICATION_SHOWN)
