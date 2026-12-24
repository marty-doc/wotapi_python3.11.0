# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/hangar/modifiers_hangar_view_model.py
from frameworks.wulf import Array, ViewModel

class ModifiersHangarViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(ModifiersHangarViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getModifiersDomains(self):
        return self._getArray(0)

    def setModifiersDomains(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getModifiersDomainsType():
        return unicode

    def _initialize(self):
        super(ModifiersHangarViewModel, self)._initialize()
        self._addArrayProperty('modifiersDomains', Array())
        return
