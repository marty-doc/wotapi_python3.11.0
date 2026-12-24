# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_filter_model.py
from enum import Enum
from frameworks.wulf import Array, ViewModel

class RoleSection(Enum):
    LIGHTTANK = 'light_tank'
    MEDIUMTANK = 'medium_tank'
    HEAVYTANK = 'heavy_tank'
    ATSPG = 'at_spg'


class FilterSection(Enum):
    NATIONS = 'nations'
    VEHICLETYPES = 'vehicle_types'
    LEVELS = 'levels'
    SPECIALS = 'specials'
    TEXTSEARCH = 'text_search'
    ROLES = 'roles'
    BATTLEPASS = 'battle_pass'


class VehicleFilterModel(ViewModel):
    __slots__ = ('onSaveFilter', 'onCarouselTypeChange', 'onResetFilter')

    def __init__(self, properties=4, commands=3):
        super(VehicleFilterModel, self).__init__(properties=properties, commands=commands)
        return

    def getFilters(self):
        return self._getString(0)

    def setFilters(self, value):
        self._setString(0, value)
        return

    def getDefaultFilters(self):
        return self._getString(1)

    def setDefaultFilters(self, value):
        self._setString(1, value)
        return

    def getNationsOrder(self):
        return self._getArray(2)

    def setNationsOrder(self, value):
        self._setArray(2, value)
        return

    @staticmethod
    def getNationsOrderType():
        return unicode

    def getCarouselRowCount(self):
        return self._getNumber(3)

    def setCarouselRowCount(self, value):
        self._setNumber(3, value)
        return

    def _initialize(self):
        super(VehicleFilterModel, self)._initialize()
        self._addStringProperty('filters', '')
        self._addStringProperty('defaultFilters', '{}')
        self._addArrayProperty('nationsOrder', Array())
        self._addNumberProperty('carouselRowCount', 0)
        self.onSaveFilter = self._addCommand('onSaveFilter')
        self.onCarouselTypeChange = self._addCommand('onCarouselTypeChange')
        self.onResetFilter = self._addCommand('onResetFilter')
        return
