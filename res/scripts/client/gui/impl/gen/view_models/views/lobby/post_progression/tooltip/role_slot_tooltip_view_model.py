# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/tooltip/role_slot_tooltip_view_model.py
from frameworks.wulf import Array
from gui.impl.gen.view_models.common.price_model import PriceModel
from gui.impl.gen.view_models.views.lobby.post_progression.tooltip.feature_tooltip_view_model import FeatureTooltipViewModel
from gui.impl.gen.view_models.views.lobby.post_progression.tooltip.role_model import RoleModel

class RoleSlotTooltipViewModel(FeatureTooltipViewModel):
    __slots__ = ()

    def __init__(self, properties=8, commands=0):
        super(RoleSlotTooltipViewModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def price(self):
        return self._getViewModel(3)

    @staticmethod
    def getPriceType():
        return PriceModel

    @property
    def moneyShortage(self):
        return self._getViewModel(4)

    @staticmethod
    def getMoneyShortageType():
        return PriceModel

    @property
    def chosenRole(self):
        return self._getViewModel(5)

    @staticmethod
    def getChosenRoleType():
        return RoleModel

    def getAvailableRoles(self):
        return self._getArray(6)

    def setAvailableRoles(self, value):
        self._setArray(6, value)
        return

    @staticmethod
    def getAvailableRolesType():
        return RoleModel

    def getSlots(self):
        return self._getArray(7)

    def setSlots(self, value):
        self._setArray(7, value)
        return

    @staticmethod
    def getSlotsType():
        return RoleModel

    def _initialize(self):
        super(RoleSlotTooltipViewModel, self)._initialize()
        self._addViewModelProperty('price', PriceModel())
        self._addViewModelProperty('moneyShortage', PriceModel())
        self._addViewModelProperty('chosenRole', RoleModel())
        self._addArrayProperty('availableRoles', Array())
        self._addArrayProperty('slots', Array())
        return
