# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/challenges/challenges_requester.py
from __future__ import absolute_import
import BigWorld
from challenges_common import CHALLENGES_PDATA_KEY
from gui.shared.utils.requesters.abstract import AbstractSyncDataRequester
from skeletons.gui.shared.utils.requesters import IChallengesRequester

class ChallengesRequester(AbstractSyncDataRequester, IChallengesRequester):

    def getUsedFreeRestarts(self, challengeID):
        return self.getCacheValue(challengeID, {}).get('restartsUsed', 0)

    def _preprocessValidData(self, data):
        return dict(data.get(CHALLENGES_PDATA_KEY, {}))

    def _requestCache(self, callback=None):
        BigWorld.player().challenges.getCache((lambda resID, value: self._response(resID, value, callback)))
        return
