# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/skeletons/ls_shop_controller.py
from __future__ import absolute_import
from skeletons.gui.game_control import IGameController

class ILSShopController(IGameController):
    onShopSettingsUpdated = None
    onBundlesUpdated = None

    def isEnabled(self):
        raise NotImplementedError
        return

    def keyBundles(self):
        raise NotImplementedError
        return

    def getBundleByID(self, bundleID):
        raise NotImplementedError
        return

    def getProgressPointsInBundle(self, bundleID):
        raise NotImplementedError
        return

    def purchaseBundle(self, bundleID, int):
        raise NotImplementedError
        return

    def getPurchaseCount(self, bundleID):
        raise NotImplementedError
        return

    def checkIsEnoughBundles(self):
        raise NotImplementedError
        return
