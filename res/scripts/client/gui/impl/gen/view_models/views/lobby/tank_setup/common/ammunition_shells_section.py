# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_shells_section.py
from gui.impl.gen.view_models.views.lobby.tank_setup.common.ammunition_items_section import AmmunitionItemsSection

class AmmunitionShellsSection(AmmunitionItemsSection):
    __slots__ = ()

    def __init__(self, properties=9, commands=0):
        super(AmmunitionShellsSection, self).__init__(properties=properties, commands=commands)
        return

    def getInstalledCount(self):
        return self._getNumber(6)

    def setInstalledCount(self, value):
        self._setNumber(6, value)
        return

    def getMaxCount(self):
        return self._getNumber(7)

    def setMaxCount(self, value):
        self._setNumber(7, value)
        return

    def getIsWarning(self):
        return self._getBool(8)

    def setIsWarning(self, value):
        self._setBool(8, value)
        return

    def _initialize(self):
        super(AmmunitionShellsSection, self)._initialize()
        self._addNumberProperty('installedCount', 0)
        self._addNumberProperty('maxCount', 0)
        self._addBoolProperty('isWarning', False)
        return
