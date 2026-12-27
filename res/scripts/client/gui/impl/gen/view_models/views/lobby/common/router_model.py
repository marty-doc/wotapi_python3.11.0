# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/common/router_model.py
from frameworks.wulf import ViewModel

class RouterModel(ViewModel):
    __slots__ = ('navigateTo', 'navigateBack')

    def __init__(self, properties=2, commands=2):
        super(RouterModel, self).__init__(properties=properties, commands=commands)
        return

    def getRoute(self):
        return self._getString(0)

    def setRoute(self, value):
        self._setString(0, value)
        return

    def getParams(self):
        return self._getString(1)

    def setParams(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(RouterModel, self)._initialize()
        self._addStringProperty('route', '')
        self._addStringProperty('params', '')
        self.navigateTo = self._addCommand('navigateTo')
        self.navigateBack = self._addCommand('navigateBack')
        return
