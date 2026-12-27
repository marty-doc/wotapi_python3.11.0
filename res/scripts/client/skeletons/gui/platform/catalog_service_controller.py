# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/gui/platform/catalog_service_controller.py
from __future__ import absolute_import
import adisp

class IPurchaseCache(object):

    def init(self):
        raise NotImplementedError
        return

    def fini(self):
        raise NotImplementedError
        return

    @adisp.adisp_async
    def requestPurchaseByID(self, pId, callback=None):
        return

    def getCachedPurchase(self, pId):
        return

    def getProductCode(self, pId):
        return

    def canBeRequestedFromProduct(self, data):
        return False
