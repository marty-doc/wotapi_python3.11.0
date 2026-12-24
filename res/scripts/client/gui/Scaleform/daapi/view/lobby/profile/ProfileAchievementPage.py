# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileAchievementPage.py
from __future__ import absolute_import
from gui.Scaleform.framework.entities.inject_component_adaptor import InjectComponentAdaptor
from gui.Scaleform.daapi.settings.views import VIEW_ALIAS
from gui.impl.lobby.achievements.achievements_main_view import AchievementMainView, AchievementsViewCtx

class ProfileAchievementPage(InjectComponentAdaptor):

    def __init__(self, *args):
        self.__userID = args[1]
        if len(args) > 3 and args[3]:
            self.__closeCallback = args[3].get('closeCallback')
        else:
            self.__closeCallback = None
        super(ProfileAchievementPage, self).__init__()
        return

    def _makeInjectView(self):
        ctx = AchievementsViewCtx(menuName=VIEW_ALIAS.PROFILE_ACHIEVEMENTS_PAGE, userID=self.__userID, closeCallback=self.__closeCallback)
        self.__view = AchievementMainView(ctx)
        return self.__view

    def onSectionActivated(self):
        return

    def onSectionDeactivated(self):
        return
