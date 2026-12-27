# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/gui/shared/promo.py


class IPromoLogger(object):

    def logAction(self, **kwargs):
        raise NotImplementedError
        return

    def logTeaserAction(self, teaserData, **kwargs):
        raise NotImplementedError
        return

    def getLoggingFuture(self, teaserData=None, **kwargs):
        raise NotImplementedError
        return

    def fini(self):
        raise NotImplementedError
        return
