# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/battle/shared/hud_view_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class HudDisplay(Enum):
    ALL = 'all'
    NONE = 'none'


class HudViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(HudViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getDisplay(self):
        return HudDisplay(self._getString(0))

    def setDisplay(self, value):
        self._setString(0, value.value)
        return

    def _initialize(self):
        super(HudViewModel, self)._initialize()
        self._addStringProperty('display', HudDisplay.ALL.value)
        return
