# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_main_menu_model.py
from frameworks.wulf import Array, ViewModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.ho_main_menu_tab_model import HoMainMenuTabModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.ho_trigger_hint_tabs_model import HoTriggerHintTabsModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.ho_widget_friend_info_model import HoWidgetFriendInfoModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.ho_widget_level_progress_model import HoWidgetLevelProgressModel

class HoMainMenuModel(ViewModel):
    __slots__ = ('onGoToFriendsList', 'onEditName')

    def __init__(self, properties=9, commands=2):
        super(HoMainMenuModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def widgetLevelProgress(self):
        return self._getViewModel(0)

    @staticmethod
    def getWidgetLevelProgressType():
        return HoWidgetLevelProgressModel

    @property
    def widgetFriendStatus(self):
        return self._getViewModel(1)

    @staticmethod
    def getWidgetFriendStatusType():
        return HoWidgetFriendInfoModel

    @property
    def triggerHintTabs(self):
        return self._getViewModel(2)

    @staticmethod
    def getTriggerHintTabsType():
        return HoTriggerHintTabsModel

    def getItemsMenu(self):
        return self._getArray(3)

    def setItemsMenu(self, value):
        self._setArray(3, value)
        return

    @staticmethod
    def getItemsMenuType():
        return HoMainMenuTabModel

    def getStartIndexMenu(self):
        return self._getNumber(4)

    def setStartIndexMenu(self, value):
        self._setNumber(4, value)
        return

    def getCurrentView(self):
        return self._getString(5)

    def setCurrentView(self, value):
        self._setString(5, value)
        return

    def getIsAnimationLevelUp(self):
        return self._getBool(6)

    def setIsAnimationLevelUp(self, value):
        self._setBool(6, value)
        return

    def getHasChangedViewAnimation(self):
        return self._getBool(7)

    def setHasChangedViewAnimation(self, value):
        self._setBool(7, value)
        return

    def getHasEditNameButton(self):
        return self._getBool(8)

    def setHasEditNameButton(self, value):
        self._setBool(8, value)
        return

    def _initialize(self):
        super(HoMainMenuModel, self)._initialize()
        self._addViewModelProperty('widgetLevelProgress', HoWidgetLevelProgressModel())
        self._addViewModelProperty('widgetFriendStatus', HoWidgetFriendInfoModel())
        self._addViewModelProperty('triggerHintTabs', HoTriggerHintTabsModel())
        self._addArrayProperty('itemsMenu', Array())
        self._addNumberProperty('startIndexMenu', 0)
        self._addStringProperty('currentView', '')
        self._addBoolProperty('isAnimationLevelUp', False)
        self._addBoolProperty('hasChangedViewAnimation', False)
        self._addBoolProperty('hasEditNameButton', True)
        self.onGoToFriendsList = self._addCommand('onGoToFriendsList')
        self.onEditName = self._addCommand('onEditName')
        return
