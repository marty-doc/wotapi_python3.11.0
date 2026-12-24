# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/consumables_setup_model.py
from gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.base_setup_model import BaseSetupModel

class ConsumablesSetupModel(BaseSetupModel):
    __slots__ = ()

    def __init__(self, properties=6, commands=7):
        super(ConsumablesSetupModel, self).__init__(properties=properties, commands=commands)
        return

    def getTempString(self):
        return self._getString(5)

    def setTempString(self, value):
        self._setString(5, value)
        return

    def _initialize(self):
        super(ConsumablesSetupModel, self)._initialize()
        self._addStringProperty('tempString', '')
        return
