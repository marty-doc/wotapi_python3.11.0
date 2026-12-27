# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/cgf_components/client_worlds_helpers.py
from __future__ import absolute_import
import enum, BattleReplay
from constants import IS_UE_EDITOR
from helpers import isPlayerAccount, isPlayerAvatar

class ClientWorld(enum.IntEnum):
    NONE = 0
    BATTLE = 1
    HANGAR = 2
    EDITOR = 4
    AllWorlds = BATTLE | HANGAR | EDITOR


def getClientWorld():
    if IS_UE_EDITOR:
        clientWorld = ClientWorld.EDITOR
    elif isPlayerAccount():
        clientWorld = ClientWorld.HANGAR
    elif isPlayerAvatar() or BattleReplay.isPlaying() or BattleReplay.isServerSideReplay():
        clientWorld = ClientWorld.BATTLE
    else:
        clientWorld = ClientWorld.NONE
    return clientWorld


def clientWorldsPredicate(clientWorlds):

    def predicate(_):
        return bool(getClientWorld() & clientWorlds)

    return predicate
