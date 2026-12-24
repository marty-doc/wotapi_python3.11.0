# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_ammo_setup_view.py
from gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model import AmmunitionSetupViewModel

class ExtAmmoSetupView(AmmunitionSetupViewModel):
    __slots__ = ('onSwitch', )

    def __init__(self, properties=8, commands=5):
        super(ExtAmmoSetupView, self).__init__(properties=properties, commands=commands)
        return

    def _initialize(self):
        super(ExtAmmoSetupView, self)._initialize()
        self.onSwitch = self._addCommand('onSwitch')
        return
