# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/common/settings_model.py
from frameworks.wulf import ViewModel

class SettingsModel(ViewModel):
    __slots__ = ('onUpdateSetting', )

    def __init__(self, properties=1, commands=1):
        super(SettingsModel, self).__init__(properties=properties, commands=commands)
        return

    def getReadOnly(self):
        return self._getBool(0)

    def setReadOnly(self, value):
        self._setBool(0, value)
        return

    def _initialize(self):
        super(SettingsModel, self)._initialize()
        self._addBoolProperty('readOnly', False)
        self.onUpdateSetting = self._addCommand('onUpdateSetting')
        return
