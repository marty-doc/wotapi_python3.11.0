# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_resource_shop_tooltip_model.py
from frameworks.wulf import ViewModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.ho_resource_model import HoResourceModel

class HoResourceShopTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(HoResourceShopTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def resource(self):
        return self._getViewModel(0)

    @staticmethod
    def getResourceType():
        return HoResourceModel

    def _initialize(self):
        super(HoResourceShopTooltipModel, self)._initialize()
        self._addViewModelProperty('resource', HoResourceModel())
        return
