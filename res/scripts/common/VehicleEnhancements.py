# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/VehicleEnhancements.py
from __future__ import absolute_import
from future.utils import viewvalues
from items.vehicles import EnhancementItem

class VehicleEnhancements(object):

    def __init__(self, enhancements):
        self.factors = []
        for items in viewvalues(enhancements):
            for enhancement in viewvalues(items):
                if 'factors' in enhancement:
                    self.factors.extend([EnhancementItem(factor['name'], factor['value'], factor['operation']) for factor in enhancement['factors']])

        return

    def onCollectFactors(self, factors):
        for factor in self.factors:
            factors[factor.name] = factor.applyFactor(factors[factor.name])

        return
