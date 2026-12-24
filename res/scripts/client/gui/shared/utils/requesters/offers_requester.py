# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/shared/utils/requesters/offers_requester.py
from __future__ import absolute_import
import BigWorld
from gui.shared.utils.requesters.abstract import AbstractSyncDataRequester
from skeletons.gui.shared.utils.requesters import IOffersRequester

class OffersRequester(AbstractSyncDataRequester, IOffersRequester):

    def getReceivedGifts(self, offerID):
        return self.__getOffer(offerID).get('gifts', {})

    def isBannerSeen(self, offerID):
        return self.__getOffer(offerID).get('bannerSeen', False)

    def _requestCache(self, callback=None):
        BigWorld.player().offers.getCache((lambda resID, value: self._response(resID, value, callback)))
        return

    def __getOffer(self, offerID):
        return self.getCacheValue('offersData', {}).get(offerID, {})
