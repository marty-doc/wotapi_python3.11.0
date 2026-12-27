# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/messenger.py


class IMessengerEntry(object):

    @property
    def protos(self):
        raise NotImplementedError
        return

    @property
    def storage(self):
        raise NotImplementedError
        return

    @property
    def gui(self):
        raise NotImplementedError
        return

    def init(self):
        raise NotImplementedError
        return

    def fini(self):
        raise NotImplementedError
        return

    def onAccountShowGUI(self):
        raise NotImplementedError
        return

    def onAvatarInitGUI(self):
        raise NotImplementedError
        return

    def onAvatarShowGUI(self):
        raise NotImplementedError
        return
