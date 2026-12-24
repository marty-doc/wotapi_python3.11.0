# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/loadout/shells/fun_random_custom_shell_slot.py
from gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot import BaseAmmunitionSlot

class FunRandomCustomShellSlot(BaseAmmunitionSlot):
    __slots__ = ()

    def __init__(self, properties=17, commands=0):
        super(FunRandomCustomShellSlot, self).__init__(properties=properties, commands=commands)
        return

    def getCount(self):
        return self._getNumber(13)

    def setCount(self, value):
        self._setNumber(13, value)
        return

    def getOriginalIdx(self):
        return self._getNumber(14)

    def setOriginalIdx(self, value):
        self._setNumber(14, value)
        return

    def getImageNameOverride(self):
        return self._getString(15)

    def setImageNameOverride(self, value):
        self._setString(15, value)
        return

    def getTooltipOverride(self):
        return self._getString(16)

    def setTooltipOverride(self, value):
        self._setString(16, value)
        return

    def _initialize(self):
        super(FunRandomCustomShellSlot, self)._initialize()
        self._addNumberProperty('count', 0)
        self._addNumberProperty('originalIdx', 0)
        self._addStringProperty('imageNameOverride', '')
        self._addStringProperty('tooltipOverride', '')
        return
