# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/game_loading/loggers.py
import logging

def getLogger(loggerName):
    return logging.getLogger(('GameLoading.{}').format(loggerName))


def getSequencesViewHistoryLogger():
    return getLogger('SequencesViewHistory')


def getCdnConfigLogger():
    return getLogger('CdnConfig')


def getCdnCacheLogger():
    return getLogger('CdnCache')


def getResourcesLogger():
    return getLogger('Resources')


def getStatesLogger():
    return getLogger('States')


def getTransitionsLogger():
    return getLogger('Transitions')


def getStateMachineLogger():
    return getLogger('StateMachine')


def getLoaderSettingsLogger():
    return getLogger('LoaderSettings')


def getLoaderLogger():
    return getLogger('Loader')
