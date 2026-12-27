# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/gui/prb_control.py


class IPrbControlLoader(object):
    __slots__ = ()

    def init(self):
        raise NotImplementedError
        return

    def fini(self):
        raise NotImplementedError
        return

    def getDispatcher(self):
        raise NotImplementedError
        return

    def getInvitesManager(self):
        raise NotImplementedError
        return

    def getAutoInvitesNotifier(self):
        raise NotImplementedError
        return

    def getPeripheriesHandler(self):
        raise NotImplementedError
        return

    def getStorage(self):
        raise NotImplementedError
        return

    def isEnabled(self):
        raise NotImplementedError
        return

    def setEnabled(self, enabled):
        raise NotImplementedError
        return

    def onAccountShowGUI(self, ctx):
        raise NotImplementedError
        return

    def onAvatarBecomePlayer(self):
        raise NotImplementedError
        return

    def onDisconnected(self):
        raise NotImplementedError
        return
