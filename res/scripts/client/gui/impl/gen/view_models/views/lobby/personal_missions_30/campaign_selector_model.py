# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/campaign_selector_model.py
from enum import Enum
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.personal_missions_30.campaign_model import CampaignModel

class CampaignSelectorViewState(Enum):
    FIRST_TWO = 'firstTwo'
    THIRD = 'third'
    COMPLETED_WITH_HONOR = 'completedWithHonor'
    LOCKED = 'locked'


class CampaignSelectorModel(ViewModel):
    __slots__ = ('onOperation', 'switchCampaign', 'onClose')
    OPERATION_ID = 'operationId'
    CAMPAIGNS_STATE = 'campaignsState'
    FIRST_ACTIVATE = 'firstActivate'

    def __init__(self, properties=4, commands=3):
        super(CampaignSelectorModel, self).__init__(properties=properties, commands=commands)
        return

    def getCampaigns(self):
        return self._getArray(0)

    def setCampaigns(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getCampaignsType():
        return CampaignModel

    def getBlockedByVehicle(self):
        return self._getBool(1)

    def setBlockedByVehicle(self, value):
        self._setBool(1, value)
        return

    def getFirstTimeEntrance(self):
        return self._getBool(2)

    def setFirstTimeEntrance(self, value):
        self._setBool(2, value)
        return

    def getCampaignSelectorViewState(self):
        return CampaignSelectorViewState(self._getString(3))

    def setCampaignSelectorViewState(self, value):
        self._setString(3, value.value)
        return

    def _initialize(self):
        super(CampaignSelectorModel, self)._initialize()
        self._addArrayProperty('campaigns', Array())
        self._addBoolProperty('blockedByVehicle', False)
        self._addBoolProperty('firstTimeEntrance', False)
        self._addStringProperty('campaignSelectorViewState')
        self.onOperation = self._addCommand('onOperation')
        self.switchCampaign = self._addCommand('switchCampaign')
        self.onClose = self._addCommand('onClose')
        return
