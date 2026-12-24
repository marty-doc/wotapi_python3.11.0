# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/nation_change/nation_change_screen_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen.view_models.views.lobby.nation_change.nation_change_tank_slot_model import NationChangeTankSlotModel

class NationChangeScreenModel(ViewModel):
    __slots__ = ('onCloseBtnClick', 'onSwitchBtnClick', 'onCancelBtnClick', 'onHangarBtnClick',
                 'onDogClick')

    def __init__(self, properties=15, commands=5):
        super(NationChangeScreenModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def currentNation(self):
        return self._getViewModel(0)

    @staticmethod
    def getCurrentNationType():
        return NationChangeTankSlotModel

    @property
    def targetNation(self):
        return self._getViewModel(1)

    @staticmethod
    def getTargetNationType():
        return NationChangeTankSlotModel

    def getCurrentTankLvl(self):
        return self._getString(2)

    def setCurrentTankLvl(self, value):
        self._setString(2, value)
        return

    def getTargetTankLvl(self):
        return self._getString(3)

    def setTargetTankLvl(self, value):
        self._setString(3, value)
        return

    def getCurrentTankType(self):
        return self._getString(4)

    def setCurrentTankType(self, value):
        self._setString(4, value)
        return

    def getTargetTankType(self):
        return self._getString(5)

    def setTargetTankType(self, value):
        self._setString(5, value)
        return

    def getCurrenTankName(self):
        return self._getString(6)

    def setCurrenTankName(self, value):
        self._setString(6, value)
        return

    def getTargetTankName(self):
        return self._getString(7)

    def setTargetTankName(self, value):
        self._setString(7, value)
        return

    def getCurrentTankSetupsNumber(self):
        return self._getNumber(8)

    def setCurrentTankSetupsNumber(self, value):
        self._setNumber(8, value)
        return

    def getTargetTankSetupsNumber(self):
        return self._getNumber(9)

    def setTargetTankSetupsNumber(self, value):
        self._setNumber(9, value)
        return

    def getCurrentNation(self):
        return self._getString(10)

    def setCurrentNation(self, value):
        self._setString(10, value)
        return

    def getTargetNation(self):
        return self._getString(11)

    def setTargetNation(self, value):
        self._setString(11, value)
        return

    def getCurrentTankTooltipHeader(self):
        return self._getString(12)

    def setCurrentTankTooltipHeader(self, value):
        self._setString(12, value)
        return

    def getCurrentTankTooltipBody(self):
        return self._getString(13)

    def setCurrentTankTooltipBody(self, value):
        self._setString(13, value)
        return

    def getIsSlotAnimPlaying(self):
        return self._getBool(14)

    def setIsSlotAnimPlaying(self, value):
        self._setBool(14, value)
        return

    def _initialize(self):
        super(NationChangeScreenModel, self)._initialize()
        self._addViewModelProperty('currentNation', NationChangeTankSlotModel())
        self._addViewModelProperty('targetNation', NationChangeTankSlotModel())
        self._addStringProperty('currentTankLvl', '')
        self._addStringProperty('targetTankLvl', '')
        self._addStringProperty('currentTankType', '')
        self._addStringProperty('targetTankType', '')
        self._addStringProperty('currenTankName', '')
        self._addStringProperty('targetTankName', '')
        self._addNumberProperty('currentTankSetupsNumber', 0)
        self._addNumberProperty('targetTankSetupsNumber', 0)
        self._addStringProperty('currentNation', '')
        self._addStringProperty('targetNation', '')
        self._addStringProperty('currentTankTooltipHeader', '')
        self._addStringProperty('currentTankTooltipBody', '')
        self._addBoolProperty('isSlotAnimPlaying', False)
        self.onCloseBtnClick = self._addCommand('onCloseBtnClick')
        self.onSwitchBtnClick = self._addCommand('onSwitchBtnClick')
        self.onCancelBtnClick = self._addCommand('onCancelBtnClick')
        self.onHangarBtnClick = self._addCommand('onHangarBtnClick')
        self.onDogClick = self._addCommand('onDogClick')
        return
