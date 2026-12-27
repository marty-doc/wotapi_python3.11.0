# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_main_menu_tab_model.py
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.ho_tab_model import HoTabModel

class HoMainMenuTabModel(HoTabModel):
    __slots__ = ()

    def __init__(self, properties=6, commands=0):
        super(HoMainMenuTabModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsEnabled(self):
        return self._getBool(5)

    def setIsEnabled(self, value):
        self._setBool(5, value)
        return

    def _initialize(self):
        super(HoMainMenuTabModel, self)._initialize()
        self._addBoolProperty('isEnabled', True)
        return
