# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_resource_tooltip_model.py
from frameworks.wulf import ViewModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.ho_resource_model import HoResourceModel

class HoResourceTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(HoResourceTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def resource(self):
        return self._getViewModel(0)

    @staticmethod
    def getResourceType():
        return HoResourceModel

    def getFirstCollectAmount(self):
        return self._getNumber(1)

    def setFirstCollectAmount(self, value):
        self._setNumber(1, value)
        return

    def getSecondCollectAmount(self):
        return self._getNumber(2)

    def setSecondCollectAmount(self, value):
        self._setNumber(2, value)
        return

    def _initialize(self):
        super(HoResourceTooltipModel, self)._initialize()
        self._addViewModelProperty('resource', HoResourceModel())
        self._addNumberProperty('firstCollectAmount', 0)
        self._addNumberProperty('secondCollectAmount', 0)
        return
