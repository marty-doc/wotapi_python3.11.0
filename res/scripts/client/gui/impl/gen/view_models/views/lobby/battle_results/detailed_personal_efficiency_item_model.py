# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_item_model.py
from frameworks.wulf import ViewModel

class DetailedPersonalEfficiencyItemModel(ViewModel):
    __slots__ = ()
    KILLED = 'targetKills'
    SPOTTED = 'spotted'
    DAMAGE_DEALT = 'damageDealt'
    PIERCINGS = 'piercings'
    STUN = 'damageAssistedStun'
    STUN_COUNT = 'stunCount'
    DAMAGE_ASSISTED = 'damageAssisted'
    CRITICAL_DAMAGE = 'criticalDamage'
    DAMAGE_BLOCKED_BY_ARMOR = 'damageBlockedByArmor'
    RICKOCHETS_RECEIVED = 'rickochetsReceived'
    NO_DAMAGE_DIRECT_HITS_RECIEVEVD = 'noDamageDirectHitsReceived'

    def __init__(self, properties=2, commands=0):
        super(DetailedPersonalEfficiencyItemModel, self).__init__(properties=properties, commands=commands)
        return

    def getParamType(self):
        return self._getString(0)

    def setParamType(self, value):
        self._setString(0, value)
        return

    def getValue(self):
        return self._getNumber(1)

    def setValue(self, value):
        self._setNumber(1, value)
        return

    def _initialize(self):
        super(DetailedPersonalEfficiencyItemModel, self)._initialize()
        self._addStringProperty('paramType', '')
        self._addNumberProperty('value', 0)
        return
