# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/login/EULA.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.meta.EULAMeta import EULAMeta
from gui.shared.events import CloseWindowEvent, OpenLinkEvent
from helpers import dependency
from skeletons.connection_mgr import IConnectionManager
from skeletons.gameplay import IGameplayLogic

class EULADlg(EULAMeta):
    connectionMgr = dependency.descriptor(IConnectionManager)
    gameplay = dependency.descriptor(IGameplayLogic)

    def __init__(self, ctx=None):
        super(EULADlg, self).__init__()
        self.__applied = False
        self.__eulaString = ctx.get('text', '')
        return

    def _populate(self):
        super(EULADlg, self)._populate()
        self.connectionMgr.onDisconnected += self.__onDisconnected
        return

    def _dispose(self):
        super(EULADlg, self)._dispose()
        self.connectionMgr.onDisconnected -= self.__onDisconnected
        self.__eulaString = None
        return

    def onWindowClose(self):
        if not self.__applied:
            self.gameplay.goToLoginByRQ()
        else:
            self.destroy()
        return

    def requestEULAText(self):
        self.as_setEULATextS(self.__eulaString)
        return

    def onApply(self):
        self.__applied = True
        self.__fireEulaClose()
        self.onWindowClose()
        return

    def onLinkClick(self, url):
        self.fireEvent(OpenLinkEvent(OpenLinkEvent.SPECIFIED, url))
        return

    def __fireEulaClose(self):
        self.fireEvent(CloseWindowEvent(CloseWindowEvent.EULA_CLOSED, self.__applied))
        return

    def __onDisconnected(self):
        self.__fireEulaClose()
        self.destroy()
        return
