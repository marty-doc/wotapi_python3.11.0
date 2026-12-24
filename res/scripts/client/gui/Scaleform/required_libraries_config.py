# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/required_libraries_config.py
from __future__ import absolute_import
from soft_exception import SoftException
LOBBY_REQUIRED_LIBRARIES = [
 3, 
 4, 
 5, 
 6, 
 7, 
 8, 
 9]
BATTLE_REQUIRED_LIBRARIES = [
 3, 
 5, 
 10, 
 11, 
 7, 
 12, 
 13]
ADDITIONAL_BATTLE_REQUIRED_LIBRARIES = {}

def addLobbyRequiredLibraries(swfList, personality):
    intersection = set(LOBBY_REQUIRED_LIBRARIES).intersection(set(swfList))
    if intersection:
        raise SoftException(('LOBBY_REQUIRED_LIBRARIES already has swf(s):{swfs}. Personality: {personality}').format(swfs=intersection, personality=personality))
    LOBBY_REQUIRED_LIBRARIES.extend(swfList)
    return


def addBattleRequiredLibraries(swfList, arenaGuiType, personality):
    intersection = set(BATTLE_REQUIRED_LIBRARIES).intersection(set(swfList))
    if intersection:
        raise SoftException(('BATTLE_REQUIRED_LIBRARIES already has swf(s):{swfs}. Personality: {personality}').format(swfs=intersection, personality=personality))
    if arenaGuiType in ADDITIONAL_BATTLE_REQUIRED_LIBRARIES:
        raise SoftException(('ADDITIONAL_BATTLE_REQUIRED_LIBRARIES already has arena gui type:{t}. Personality: {personality}').format(t=arenaGuiType, personality=personality))
    ADDITIONAL_BATTLE_REQUIRED_LIBRARIES.update({arenaGuiType: swfList})
    return
