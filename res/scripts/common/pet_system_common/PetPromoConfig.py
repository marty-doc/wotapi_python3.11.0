# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/pet_system_common/PetPromoConfig.py
from __future__ import absolute_import
import typing
from pet_system_common.pet_constants import PetPromoConsts
if typing.TYPE_CHECKING:
    from typing import List, Dict, Iterable
INVALID_PET_NAME_ID = -1

class PromoSource(object):
    QUEST_PROGRESSION = 'quest_progression'
    SHOP = 'shop'
    ALL = (QUEST_PROGRESSION, SHOP)


class PetPromoConfig(object):

    def __init__(self, config):
        self._config = config
        return

    def getPets(self):
        return self._config.get(PetPromoConsts.PETS, {})

    def isEnabled(self):
        return self._config.get(PetPromoConsts.IS_ENABLED, False)

    def getUrl(self, petID):
        return self.getPets().get(petID, {}).get(PetPromoConsts.URL, '')

    def getSources(self, petID):
        return self.getPets().get(petID, {}).get(PetPromoConsts.SOURCES, set())

    def getShopUrl(self, petID):
        return self.getPets().get(petID, {}).get(PetPromoConsts.SHOP_URL, '')

    def getAvailablePets(self, unlockedPetsIDs):
        return [petID for petID in self.getPets() if petID not in unlockedPetsIDs]
