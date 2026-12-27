# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/main_tank_setup_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.battle_boosters_setup_model import BattleBoostersSetupModel
from gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.consumables_setup_model import ConsumablesSetupModel
from gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.opt_devices_setup_model import OptDevicesSetupModel
from gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.shells_setup_model import ShellsSetupModel

class MainTankSetupModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=5, commands=0):
        super(MainTankSetupModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def consumablesSetup(self):
        return self._getViewModel(0)

    @staticmethod
    def getConsumablesSetupType():
        return ConsumablesSetupModel

    @property
    def shellsSetup(self):
        return self._getViewModel(1)

    @staticmethod
    def getShellsSetupType():
        return ShellsSetupModel

    @property
    def battleBoostersSetup(self):
        return self._getViewModel(2)

    @staticmethod
    def getBattleBoostersSetupType():
        return BattleBoostersSetupModel

    @property
    def optDevicesSetup(self):
        return self._getViewModel(3)

    @staticmethod
    def getOptDevicesSetupType():
        return OptDevicesSetupModel

    def getSelectedSetup(self):
        return self._getString(4)

    def setSelectedSetup(self, value):
        self._setString(4, value)
        return

    def _initialize(self):
        super(MainTankSetupModel, self)._initialize()
        self._addViewModelProperty('consumablesSetup', ConsumablesSetupModel())
        self._addViewModelProperty('shellsSetup', ShellsSetupModel())
        self._addViewModelProperty('battleBoostersSetup', BattleBoostersSetupModel())
        self._addViewModelProperty('optDevicesSetup', OptDevicesSetupModel())
        self._addStringProperty('selectedSetup', '')
        return
