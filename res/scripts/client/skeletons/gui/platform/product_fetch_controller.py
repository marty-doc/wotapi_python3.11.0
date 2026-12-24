# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/gui/platform/product_fetch_controller.py
from __future__ import absolute_import
import typing
from skeletons.gui.platform.controller import IPlatformRequestController
if typing.TYPE_CHECKING:
    from gui.platform.products_fetcher.fetch_result import FetchResult

class IProductFetchController(IPlatformRequestController):

    def reset(self):
        raise NotImplementedError
        return

    def getProducts(self, showWaiting=True, **kwargs):
        raise NotImplementedError
        return


class ISubscriptionProductsFetchController(IProductFetchController):
    pass


class IUserSubscriptionsFetchController(IPlatformRequestController):
    pass


class IWotShopFetchController(IProductFetchController):

    def getProducts(self, showWaiting=True, **kwargs):
        raise NotImplementedError
        return
