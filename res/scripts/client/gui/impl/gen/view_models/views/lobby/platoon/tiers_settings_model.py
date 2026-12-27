# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/platoon/tiers_settings_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.platoon.tier_button_model import TierButtonModel

class TiersSettingsModel(ViewModel):
    __slots__ = ('onSwitchTier', )

    def __init__(self, properties=1, commands=1):
        super(TiersSettingsModel, self).__init__(properties=properties, commands=commands)
        return

    def getTierButtons(self):
        return self._getArray(0)

    def setTierButtons(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getTierButtonsType():
        return TierButtonModel

    def _initialize(self):
        super(TiersSettingsModel, self)._initialize()
        self._addArrayProperty('tierButtons', Array())
        self.onSwitchTier = self._addCommand('onSwitchTier')
        return
