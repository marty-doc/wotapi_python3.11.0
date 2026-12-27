# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/platform/products_fetcher/user_subscriptions/fetch_result.py
from gui.platform.products_fetcher.fetch_result import FetchResult, ResponseStatus

class UserSubscriptionFetchResult(FetchResult):
    _CACHE_TTL = 600

    def stop(self):
        self._clearTimeoutBwCbId()
        self.status = ResponseStatus.UNDEFINED
        self.products = []
        return
