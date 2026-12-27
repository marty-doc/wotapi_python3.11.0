# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/battle_results/reusable/__init__.py
from __future__ import absolute_import
from gui.battle_results.reusable import ReusableInfoFactory
from last_stand.gui.battle_results.reusable.ext_shared import LSVehicleDetailedInfo, LSVehicleSummarizeInfo
REUSABLE_FACTORY_ITEMS = {(ReusableInfoFactory.Keys.VEHICLE_DETAILED): LSVehicleDetailedInfo, 
   (ReusableInfoFactory.Keys.VEHICLE_SUMMARIZED): LSVehicleSummarizeInfo}
