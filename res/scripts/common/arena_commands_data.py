# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/arena_commands_data.py
from __future__ import absolute_import, division
from collections import namedtuple
HESH_MAP_SIZE = 1000
HESH_GRID_STEP = 6
MAX_POSE_SIZE = HESH_MAP_SIZE // HESH_GRID_STEP

def getHashCode(pose):
    return sum([int(coord + HESH_MAP_SIZE * 0.5 + 0.5) // HESH_GRID_STEP * MAX_POSE_SIZE ** i for i, coord in enumerate(pose)])


class ArenaCommandData(namedtuple('ArenaCommandData', [
 7, 
 8, 
 9, 
 10, 
 11])):

    @staticmethod
    def getCommandData(*args, **kwargs):
        if kwargs:
            data = ArenaCommandData(kwargs.get('commandName', 'PREBATTLE_WAYPOINT'), kwargs.get('position', (0.0,
                                                                                                             0.0,
                                                                                                             0.0)), kwargs.get('team', '') or kwargs.get('teams', 'both'), kwargs.get('name', '') or kwargs.get('locationName', 'ERROR'), kwargs.get('state', 'IDLE'))
            return (
             getHashCode(kwargs['position']), data)
        else:
            return


ArenaCommandData.__new__.__defaults__ = (None, ) * len(ArenaCommandData._fields)
