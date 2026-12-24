# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client_common/common_tank_structure.py
from __future__ import absolute_import
from collections import namedtuple
import CGF
from constants import UNKNOWN_RESPAWN_ID
VehicleAppearanceCacheInfo = namedtuple('VehicleAppearanceCacheInfo', ('typeDescr',
                                                                       'health',
                                                                       'isCrewActive',
                                                                       'isTurretDetached',
                                                                       'outfitCD',
                                                                       'forceDynAttachmentLoading',
                                                                       'entityGameObject',
                                                                       'respawnID'))
VehicleAppearanceCacheInfo.__new__.__defaults__ = (
 None, 0, False, False, '', False, CGF.GameObject.INVALID_GAME_OBJECT, UNKNOWN_RESPAWN_ID)
