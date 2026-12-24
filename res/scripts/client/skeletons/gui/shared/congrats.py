# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/gui/shared/congrats.py


class ICongratsCtx(object):

    @property
    def background(self):
        raise NotImplementedError
        return

    @property
    def title(self):
        raise NotImplementedError
        return

    @property
    def description(self):
        raise NotImplementedError
        return

    @property
    def image(self):
        raise NotImplementedError
        return

    @property
    def imageAlt(self):
        raise NotImplementedError
        return

    @property
    def confirmLabel(self):
        raise NotImplementedError
        return

    @property
    def backLabel(self):
        raise NotImplementedError
        return

    def onConfirm(self):
        raise NotImplementedError
        return

    def onBack(self):
        raise NotImplementedError
        return
