# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/hangar/user_missions_plugin_model.py
from frameworks.wulf import Array, ViewModel

class UserMissionsPluginModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(UserMissionsPluginModel, self).__init__(properties=properties, commands=commands)
        return

    def getUrl(self):
        return self._getString(0)

    def setUrl(self, value):
        self._setString(0, value)
        return

    def getDependencies(self):
        return self._getArray(1)

    def setDependencies(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getDependenciesType():
        return unicode

    def _initialize(self):
        super(UserMissionsPluginModel, self)._initialize()
        self._addStringProperty('url', '')
        self._addArrayProperty('dependencies', Array())
        return
