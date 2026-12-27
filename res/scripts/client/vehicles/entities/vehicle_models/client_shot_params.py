# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/entities/vehicle_models/client_shot_params.py
from __future__ import absolute_import
import typing
from helpers_common import reprSlots

class ShotParams(object):
    __slots__ = ('sourceID', 'gunIndexDelayed', 'shellKindIdx', 'predictShooting')

    def __init__(self, sourceID, gunIndexDelayed, shellKindIdx, predictShooting):
        self.sourceID = sourceID
        self.gunIndexDelayed = gunIndexDelayed
        self.shellKindIdx = shellKindIdx
        self.predictShooting = predictShooting
        return

    __repr__ = reprSlots
