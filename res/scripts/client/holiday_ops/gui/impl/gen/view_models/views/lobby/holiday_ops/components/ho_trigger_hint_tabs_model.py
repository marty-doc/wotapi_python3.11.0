# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/ho_trigger_hint_tabs_model.py
from enum import Enum
from frameworks.wulf import Array, ViewModel

class MenuTriggerHints(Enum):
    GUESTA = 'guestA'
    TOURNAMENT = 'tournament'
    DECORATIONZONES = 'DecorationZones'
    MARKETPLACE = 'Marketplace'
    NONE = 'none'


class HoTriggerHintTabsModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(HoTriggerHintTabsModel, self).__init__(properties=properties, commands=commands)
        return

    def getActiveTabs(self):
        return self._getArray(0)

    def setActiveTabs(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getActiveTabsType():
        return unicode

    def getTriggerHintType(self):
        return MenuTriggerHints(self._getString(1))

    def setTriggerHintType(self, value):
        self._setString(1, value.value)
        return

    def _initialize(self):
        super(HoTriggerHintTabsModel, self)._initialize()
        self._addArrayProperty('activeTabs', Array())
        self._addStringProperty('triggerHintType')
        return
