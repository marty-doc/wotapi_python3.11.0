# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/basic_missions/block_status_model.py
from frameworks.wulf import ViewModel

class BlockStatusModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(BlockStatusModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsEnabled(self):
        return self._getBool(0)

    def setIsEnabled(self, value):
        self._setBool(0, value)
        return

    def getDisabilityReason(self):
        return self._getString(1)

    def setDisabilityReason(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(BlockStatusModel, self)._initialize()
        self._addBoolProperty('isEnabled', False)
        self._addStringProperty('disabilityReason', '')
        return
