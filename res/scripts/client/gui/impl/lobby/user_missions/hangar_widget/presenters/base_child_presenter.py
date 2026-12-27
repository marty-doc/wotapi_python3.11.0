# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/base_child_presenter.py
from __future__ import absolute_import
from gui.impl.lobby.user_missions.hangar_widget.services import IUserMissionWidgetService
from helpers import dependency

class UserMissionChildPresenter(object):
    GROUP = ''
    _widgetService = dependency.descriptor(IUserMissionWidgetService)

    def isVisible(self):
        return True

    def _notifyVisibilityChanged(self):
        if not self.GROUP:
            return
        self._widgetService.setGroupVisibility(self.GROUP, self.isVisible())
        return
