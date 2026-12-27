# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/submodels/rewards_categories_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class Type(Enum):
    LOOTBOX = 'lootBox'
    VEHICLES = 'vehicles'
    STYLE = 'style'
    STYLE3D = 'style_3d'
    CREWMEMBER = 'tmanToken'
    PREMIUMPLUS = 'premium_plus'
    CREDITS = 'credits'
    GOLD = 'gold'
    CRYSTAL = 'crystal'
    FREEXP = 'freeXP'
    CUSTOMIZATIONS = 'customizations'
    ATTACHMENT = 'attachment'
    EXPERIMENTALEQUIPMENT = 'experimental_equipment'
    COMPONENTS = 'equipCoin'
    IMPROVEDEQUIPMENT = 'improved_equipment'
    BOUNTYEQUIPMENT = 'trophy_equipment'
    STANDARDEQUIPMENT = 'standard_equipment'
    DIRECTIVES = 'battleBooster_gift'
    MENTORINGLICENSE = 'mentoringLicense'
    CREWBOOK = 'crewBook'
    GUIDE = 'guide'
    BROCHURE = 'brochure'
    RECERTIFICATIONFORM = 'recertificationForm'
    BLUEPRINTS = 'blueprints'
    BATTLEBONUSX5 = 'battle_bonus_x5'
    CREWBONUSX3 = 'crew_bonus_x3'
    PERSONALRESERVES = 'personal_reserves'
    CONSUMABLES = 'consumables'
    RATIONS = 'rations'


class RewardsCategoriesModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(RewardsCategoriesModel, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return self._getString(0)

    def setType(self, value):
        self._setString(0, value)
        return

    def getCount(self):
        return self._getNumber(1)

    def setCount(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(RewardsCategoriesModel, self)._initialize()
        self._addStringProperty('type', '')
        self._addNumberProperty('count', 0)
        return
