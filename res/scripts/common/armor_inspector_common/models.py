# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/armor_inspector_common/models.py
from __future__ import absolute_import
import typing
from dict2model import models

class ArmorInspectorConfigModel(models.Model):
    __slots__ = ('enabled', 'linkButtonURL', 'disabledVehicle')

    def __init__(self, enabled, linkButtonURL, disabledVehicle):
        super(ArmorInspectorConfigModel, self).__init__()
        self.enabled = enabled
        self.linkButtonURL = linkButtonURL
        self.disabledVehicle = disabledVehicle
        return

    def _reprArgs(self):
        return ('enabled={} linkButtonURL={} disabledVehicle={}').format(self.enabled, self.linkButtonURL, self.disabledVehicle)

    def isDisabledForVehicle(self, vehicleName):
        return vehicleName in self.disabledVehicle
