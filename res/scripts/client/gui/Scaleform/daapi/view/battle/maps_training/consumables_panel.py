# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/battle/maps_training/consumables_panel.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.battle.shared.consumables_panel import ConsumablesPanel
from gui.Scaleform.genConsts.CONSUMABLES_PANEL_SETTINGS import CONSUMABLES_PANEL_SETTINGS

class MapsTrainingConsumablesPanel(ConsumablesPanel):

    def _getPanelSettings(self):
        return CONSUMABLES_PANEL_SETTINGS.MAPS_TRAINING_SETTINGS_ID
