# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/invites.py
from __future__ import absolute_import
from enumerations import Enumeration
INVITE_TYPES = Enumeration('InviteTypes', [
 4, 
 5, 
 6, 
 7, 
 8])
_g_invitesConfig = {(INVITE_TYPES.BARTER.index()): {'TTL': 900, 'keepInArchive': 3600, 'checkIgnore': True}, 
   (INVITE_TYPES.TEAM.index()): {'TTL': (-1), 'keepInArchive': (-1), 'checkIgnore': True}, (INVITE_TYPES.CLAN.index()): {'TTL': (-1), 'keepInArchive': (-1), 'checkIgnore': True}, (INVITE_TYPES.TRAINING_ROOM.index()): {'TTL': 900, 'keepInArchive': 3600, 'checkIgnore': True}, 
   (INVITE_TYPES.PREBATTLE.index()): {'TTL': 900, 'keepInArchive': 3600, 'checkIgnore': True}}
_g_defaultInviteConfig = {'TTL': (-1), 'keepInArchive': (-1), 'checkIgnore': True}

def getInviteConfig(inviteTypeIdx):
    return _g_invitesConfig.get(inviteTypeIdx, _g_defaultInviteConfig)


INVITE_STATUS = Enumeration('Invite statuses', [
 'accepted',
 'rejected',
 'invalid',
 'invalidTTL'])
