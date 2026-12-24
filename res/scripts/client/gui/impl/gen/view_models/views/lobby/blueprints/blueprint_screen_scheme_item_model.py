# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/blueprints/blueprint_screen_scheme_item_model.py
from frameworks.wulf import ViewModel

class BlueprintScreenSchemeItemModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(BlueprintScreenSchemeItemModel, self).__init__(properties=properties, commands=commands)
        return

    def getReceived(self):
        return self._getBool(0)

    def setReceived(self, value):
        self._setBool(0, value)
        return

    def getIsNew(self):
        return self._getBool(1)

    def setIsNew(self, value):
        self._setBool(1, value)
        return

    def _initialize(self):
        super(BlueprintScreenSchemeItemModel, self)._initialize()
        self._addBoolProperty('received', False)
        self._addBoolProperty('isNew', False)
        return
