# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: one_time_gift/scripts/client/one_time_gift/gui/impl/gen/view_models/views/lobby/nation_view_model.py
from frameworks.wulf import Array, ViewModel
from one_time_gift.gui.impl.gen.view_models.views.lobby.branch_view_model import BranchViewModel

class NationViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(NationViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getNation(self):
        return self._getString(0)

    def setNation(self, value):
        self._setString(0, value)
        return

    def getBranches(self):
        return self._getArray(1)

    def setBranches(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getBranchesType():
        return BranchViewModel

    def _initialize(self):
        super(NationViewModel, self)._initialize()
        self._addStringProperty('nation', '')
        self._addArrayProperty('branches', Array())
        return
