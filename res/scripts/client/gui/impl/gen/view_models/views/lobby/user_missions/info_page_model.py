# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/info_page_model.py
from frameworks.wulf import ViewModel

class InfoPageModel(ViewModel):
    __slots__ = ('onClose', )

    def __init__(self, properties=3, commands=1):
        super(InfoPageModel, self).__init__(properties=properties, commands=commands)
        return

    def getRerollInterval(self):
        return self._getNumber(0)

    def setRerollInterval(self, value):
        self._setNumber(0, value)
        return

    def getIsWeeklySectionAvailable(self):
        return self._getBool(1)

    def setIsWeeklySectionAvailable(self, value):
        self._setBool(1, value)
        return

    def getStandardBlockPlugin(self):
        return self._getString(2)

    def setStandardBlockPlugin(self, value):
        self._setString(2, value)
        return

    def _initialize(self):
        super(InfoPageModel, self)._initialize()
        self._addNumberProperty('rerollInterval', 0)
        self._addBoolProperty('isWeeklySectionAvailable', False)
        self._addStringProperty('standardBlockPlugin', '')
        self.onClose = self._addCommand('onClose')
        return
