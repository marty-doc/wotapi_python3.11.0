# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/blueprints/BlueprintTypes.py
from __future__ import absolute_import
from wotdecorators import singleton

@singleton
class BlueprintTypes(object):
    NONE = 0
    VEHICLE = 1
    NATIONAL = 2
    INTELLIGENCE_DATA = 3
    UNIVERSAL = (
     NATIONAL, INTELLIGENCE_DATA)
    ALL = (NATIONAL, VEHICLE, INTELLIGENCE_DATA)
