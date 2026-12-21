# Source Generated with Decompyle++
# File: antispam_message.pyc (Python 2.7)

from __future__ import absolute_import
from constants import IS_CHINA
from account_helpers.settings_core.ServerSettingsManager import SETTINGS_SECTIONS
from account_helpers.settings_core.settings_constants import CONTACTS
from helpers import dependency
from skeletons.account_helpers.settings_core import ISettingsCore
MAX_ANTISPAM_MESSAGES = 3
_isClosed = False

def isShown():
    if IS_CHINA or _getCounter() < MAX_ANTISPAM_MESSAGES:
        return not _isClosed
    return _getCounter() < MAX_ANTISPAM_MESSAGES


def close():
    global _isClosed
    counter = _getCounter()
    newCounter = min(counter + 1, MAX_ANTISPAM_MESSAGES)
    _isClosed = True
    if newCounter != counter:
        _setCounter(newCounter)


def reset():
    global _isClosed
    _isClosed = False


def _getCounter(settingsCore = None):
    return settingsCore.serverSettings.getSectionSettings(SETTINGS_SECTIONS.CONTACTS, CONTACTS.ANTISPAM_MESSAGES_COUNTER, default = 0)

_getCounter = dependency.replace_none_kwargs(settingsCore = ISettingsCore)(_getCounter)

def _setCounter(counter, settingsCore = None):
    return settingsCore.serverSettings.setSectionSettings(SETTINGS_SECTIONS.CONTACTS, {
        CONTACTS.ANTISPAM_MESSAGES_COUNTER: counter })

_setCounter = dependency.replace_none_kwargs(settingsCore = ISettingsCore)(_setCounter)

