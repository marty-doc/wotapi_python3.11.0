# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/web/client_web_api/exchange/__init__.py
from __future__ import absolute_import
from exchange.personal_discounts_constants import EXCHANGE_RATE_TYPES
from helpers import dependency
from skeletons.gui.game_control import IExchangeRatesWithDiscountsProvider
from web.client_web_api.api import C2WHandler, c2w

class PersonalExchangeRatesDiscountsEventHandler(C2WHandler):
    __exchangeRatesProvider = dependency.descriptor(IExchangeRatesWithDiscountsProvider)

    def init(self):
        super(PersonalExchangeRatesDiscountsEventHandler, self).init()
        for exchangeType in EXCHANGE_RATE_TYPES:
            self.__exchangeRatesProvider.get(exchangeType).onUpdated += self.__sendNotify

        return

    def fini(self):
        for exchangeType in EXCHANGE_RATE_TYPES:
            self.__exchangeRatesProvider.get(exchangeType).onUpdated -= self.__sendNotify

        super(PersonalExchangeRatesDiscountsEventHandler, self).fini()
        return

    @c2w(name='personal_exchange_rates_discounts_changed')
    def __sendNotify(self):
        return
