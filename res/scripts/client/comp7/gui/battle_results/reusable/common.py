# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/battle_results/reusable/common.py
from __future__ import absolute_import
from gui.battle_results.reusable.common import CommonInfo

class Comp7CommonInfo(CommonInfo):
    __slots__ = ('__bannedVehicles', )

    def __init__(self, *args, **kwargs):
        super(Comp7CommonInfo, self).__init__(*args, **kwargs)
        self.__bannedVehicles = kwargs.get('comp7BannedVehicles', {})
        return

    @property
    def bannedVehicles(self):
        return self.__bannedVehicles
