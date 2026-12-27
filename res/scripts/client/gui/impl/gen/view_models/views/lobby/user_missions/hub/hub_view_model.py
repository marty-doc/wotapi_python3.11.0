# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/hub_view_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.user_missions.hub.tab_model import TabModel

class HubViewModel(ViewModel):
    __slots__ = ('onTabChange', 'onContentLayoutChanged')

    def __init__(self, properties=2, commands=2):
        super(HubViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getCurrentTabId(self):
        return self._getString(0)

    def setCurrentTabId(self, value):
        self._setString(0, value)
        return

    def getTabsList(self):
        return self._getArray(1)

    def setTabsList(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getTabsListType():
        return TabModel

    def _initialize(self):
        super(HubViewModel, self)._initialize()
        self._addStringProperty('currentTabId', '')
        self._addArrayProperty('tabsList', Array())
        self.onTabChange = self._addCommand('onTabChange')
        self.onContentLayoutChanged = self._addCommand('onContentLayoutChanged')
        return
