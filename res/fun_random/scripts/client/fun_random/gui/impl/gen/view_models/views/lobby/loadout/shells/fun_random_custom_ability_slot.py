# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/loadout/shells/fun_random_custom_ability_slot.py
from gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot import BaseAmmunitionSlot

class FunRandomCustomAbilitySlot(BaseAmmunitionSlot):
    __slots__ = ()

    def __init__(self, properties=14, commands=0):
        super(FunRandomCustomAbilitySlot, self).__init__(properties=properties, commands=commands)
        return

    def getTooltipAlias(self):
        return self._getString(13)

    def setTooltipAlias(self, value):
        self._setString(13, value)
        return

    def _initialize(self):
        super(FunRandomCustomAbilitySlot, self)._initialize()
        self._addStringProperty('tooltipAlias', '')
        return
