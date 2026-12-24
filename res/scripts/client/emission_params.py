# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/emission_params.py
from __future__ import absolute_import
from collections import namedtuple
EmissionParams = namedtuple('EmissionParams', ('emissionTexture', 'emissionDeferredPower',
                                               'emissionForwardPower'))
EmissionParams.__new__.__defaults__ = ('', 1.0, 1.0)

def getEmissionParams(item):
    if item is not None and item.emissionParams is not None and item.emissionParams.emissionTexture:
        return EmissionParams(emissionTexture=item.emissionParams.emissionTexture, emissionDeferredPower=item.emissionParams.emissionDeferredPower, emissionForwardPower=item.emissionParams.emissionForwardPower)
    else:
        return
