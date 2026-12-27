# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_modifiers/scripts/client/battle_modifiers/gui/impl/gen/view_models/views/lobby/tooltips/modifiers_domain_tooltip_view_model.py
from frameworks.wulf import Array, ViewModel
from battle_modifiers.gui.impl.gen.view_models.views.lobby.feature.modifier_model import ModifierModel

class ModifiersDomainTooltipViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(ModifiersDomainTooltipViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getModifiersDomain(self):
        return self._getString(0)

    def setModifiersDomain(self, value):
        self._setString(0, value)
        return

    def getModifiers(self):
        return self._getArray(1)

    def setModifiers(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getModifiersType():
        return ModifierModel

    def _initialize(self):
        super(ModifiersDomainTooltipViewModel, self)._initialize()
        self._addStringProperty('modifiersDomain', '')
        self._addArrayProperty('modifiers', Array())
        return
