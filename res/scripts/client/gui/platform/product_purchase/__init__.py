# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/platform/product_purchase/__init__.py
import typing
from skeletons.gui.platform.product_purchase_controller import IWotShopPurchaseController
from gui.platform.product_purchase.wot_shop_purchase_controller import WotShopPurchaseController
if typing.TYPE_CHECKING:
    from helpers.dependency import DependencyManager
__all__ = ('getProductPurchaseControllers', )

def getProductPurchaseControllers(manager):
    wotShopController = WotShopPurchaseController()
    manager.addInstance(IWotShopPurchaseController, wotShopController)
    return
