# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/basic_missions_tab_model.py
from frameworks.wulf import ViewModel

class BasicMissionsTabModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(BasicMissionsTabModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsDailySectionAvailable(self):
        return self._getBool(0)

    def setIsDailySectionAvailable(self, value):
        self._setBool(0, value)
        return

    def getIsWeeklySectionAvailable(self):
        return self._getBool(1)

    def setIsWeeklySectionAvailable(self, value):
        self._setBool(1, value)
        return

    def getIsPMSectionAvailable(self):
        return self._getBool(2)

    def setIsPMSectionAvailable(self, value):
        self._setBool(2, value)
        return

    def _initialize(self):
        super(BasicMissionsTabModel, self)._initialize()
        self._addBoolProperty('isDailySectionAvailable', False)
        self._addBoolProperty('isWeeklySectionAvailable', False)
        self._addBoolProperty('isPMSectionAvailable', False)
        return
