# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/impl/lobby/tank_setup/configuration.py
from __future__ import absolute_import
from gui.impl.lobby.tank_setup.configurations.consumable import ConsumableTabsController, ConsumableTabs
from last_stand.gui.impl.lobby.tank_setup.array_provider import LSConsumableProvider

class LastStandTabsController(ConsumableTabsController):
    __slots__ = ()

    def _getAllProviders(self):
        return {(ConsumableTabs.DEFAULT): LSConsumableProvider}
