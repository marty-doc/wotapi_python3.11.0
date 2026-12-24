# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/need_repair_model.py
from gui.impl.gen.view_models.views.lobby.common.dialog_with_exchange import DialogWithExchange
from gui.impl.gen.view_models.views.lobby.tank_setup.common.deal_panel_model import DealPanelModel
from gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.main_content.need_repair_content import NeedRepairContent

class NeedRepairModel(DialogWithExchange):
    __slots__ = ()

    def __init__(self, properties=17, commands=3):
        super(NeedRepairModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def dealPanel(self):
        return self._getViewModel(15)

    @staticmethod
    def getDealPanelType():
        return DealPanelModel

    @property
    def needRepairContent(self):
        return self._getViewModel(16)

    @staticmethod
    def getNeedRepairContentType():
        return NeedRepairContent

    def _initialize(self):
        super(NeedRepairModel, self)._initialize()
        self._addViewModelProperty('dealPanel', DealPanelModel())
        self._addViewModelProperty('needRepairContent', NeedRepairContent())
        return
