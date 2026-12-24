# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/prb_control/formatters/__init__.py
from __future__ import unicode_literals
import time
from datetime import datetime
from gui.impl import backport
from gui.impl.gen import R
from gui.prb_control import prb_getters
from helpers import html, i18n
from helpers.time_utils import makeLocalServerTime
DETACHMENT_IS_NOT_SET = -1

def makePrebattleWaitingID(requestName):
    return (bu'{0:>s}/{1:>s}').format(prb_getters.getPrebattleTypeName().lower(), requestName)


def getPrebattleLocalizedString(string, led=None, escapeHtml=False):
    result = bu''
    if led:
        result = led.get(string, bu'')
        if escapeHtml:
            html.escape(result)
    return result


def getPrebattleEventName(extraData=None, escapeHtml=False):
    led = prb_getters.getPrebattleLocalizedData(extraData)
    if led:
        return getPrebattleLocalizedString(bu'event_name', led, escapeHtml)
    return bu''


def getPrebattleSessionName(extraData=None, escapeHtml=False):
    led = prb_getters.getPrebattleLocalizedData(extraData)
    if led:
        return getPrebattleLocalizedString(bu'session_name', led, escapeHtml)
    return bu''


def getPrebattleDescription(extraData=None, escapeHtml=False):
    led = prb_getters.getPrebattleLocalizedData(extraData)
    if led:
        return getPrebattleLocalizedString(bu'desc', led, escapeHtml)
    return bu''


def getPrebattleFullDescription(extraData=None, escapeHtml=False):
    led = prb_getters.getPrebattleLocalizedData(extraData)
    description = bu''
    if led:
        eventName = getPrebattleLocalizedString(bu'event_name', led, escapeHtml)
        sessionName = getPrebattleLocalizedString(bu'session_name', led, escapeHtml)
        description = (bu'{0:>s}: {1:>s}').format(eventName, sessionName)
    return description


def getPrebattleOpponents(extraData, escapeHtml=False):
    first = bu''
    second = bu''
    if bu'opponents' in extraData:
        opponents = extraData[bu'opponents']
        first = opponents.get(bu'1', {}).get(bu'name', bu'')
        second = opponents.get(bu'2', {}).get(bu'name', bu'')
        if escapeHtml:
            first = html.escape(first)
            second = html.escape(second)
    return (
     first, second)


def getPrebattleOpponentsString(extraData, escapeHtml=False):
    first, second = getPrebattleOpponents(extraData, escapeHtml=escapeHtml)
    result = bu''
    if first and second:
        result = i18n.makeString(bu'#menu:opponents', firstOpponent=first, secondOpponent=second)
    elif bu'type' in extraData:
        result = extraData[bu'type']
    return result


def getPrebattleStartTimeString(startTime):
    startTimeString = backport.getLongTimeFormat(startTime)
    if startTime - time.time() > 86400:
        startTimeString = (bu'{0:>s} {1:>s}').format(backport.getLongDateFormat(startTime), startTimeString)
    return startTimeString


def getBattleSessionStartTimeString(startTime):
    startTimeString = getPrebattleStartTimeString(startTime)
    return (bu'{} {}').format(backport.text(R.strings.prebattle.title.battleSession.startTime()), startTimeString)


def getStartTimeLeft(startTime):
    if startTime:
        startTime = makeLocalServerTime(startTime)
        if datetime.utcfromtimestamp(startTime) > datetime.utcnow():
            return (datetime.utcfromtimestamp(startTime) - datetime.utcnow()).seconds
    return 0


def getBattleSessionDetachment(extraData, clanDBID):
    detachment = DETACHMENT_IS_NOT_SET
    vehicleLvl = extraData.get(bu'front_level', 0)
    teamIndex = 0
    for opponentIndex, opponentData in extraData.get(bu'opponents', {}).items():
        if opponentData.get(bu'id') == clanDBID:
            prebattleDetachmentId = opponentData.get(bu'detachment')
            detachment = prebattleDetachmentId if prebattleDetachmentId is not None else DETACHMENT_IS_NOT_SET
            teamIndex = int(opponentIndex)

    return (
     detachment, vehicleLvl, teamIndex)
