# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/loadout/crew/perk_model.py
from frameworks.wulf import ViewModel

class PerkModel(ViewModel):
    __slots__ = ()
    NEW_STATE = 'new'
    FREE_STATE = 'free'
    LEARNING_STATE = 'learning'
    LEARNED_STATE = 'learned'
    IRRELEVANT_STATE = 'irrelevant'

    def __init__(self, properties=2, commands=0):
        super(PerkModel, self).__init__(properties=properties, commands=commands)
        return

    def getName(self):
        return self._getString(0)

    def setName(self, value):
        self._setString(0, value)
        return

    def getState(self):
        return self._getString(1)

    def setState(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(PerkModel, self)._initialize()
        self._addStringProperty('name', '')
        self._addStringProperty('state', '')
        return
