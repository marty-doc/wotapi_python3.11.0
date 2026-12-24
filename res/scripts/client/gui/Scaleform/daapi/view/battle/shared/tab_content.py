# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/battle/shared/tab_content.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.meta.TabContentMeta import TabContentMeta
from gui.impl.battle.battle_page.tab_view import TabView
from gui.impl.gen import R

class TabContent(TabContentMeta):

    def _onPopulate(self):
        self._createInjectView()
        return

    def _makeInjectView(self):
        self.__view = TabView(R.views.battle.battle_page.TabView())
        return self.__view

    def onTabChanged(self, tabAlias):
        self.__view.handleTabChange(tabAlias)
        return
