# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/lobby_header_model.py
from gui.impl.gen.view_models.views.lobby.page.header.default_model import DefaultModel

class LobbyHeaderModel(DefaultModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(LobbyHeaderModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsHOPanelVisible(self):
        return self._getBool(1)

    def setIsHOPanelVisible(self, value):
        self._setBool(1, value)
        return

    def getIsHOEventEnabled(self):
        return self._getBool(2)

    def setIsHOEventEnabled(self, value):
        self._setBool(2, value)
        return

    def _initialize(self):
        super(LobbyHeaderModel, self)._initialize()
        self._addBoolProperty('isHOPanelVisible', False)
        self._addBoolProperty('isHOEventEnabled', False)
        return
