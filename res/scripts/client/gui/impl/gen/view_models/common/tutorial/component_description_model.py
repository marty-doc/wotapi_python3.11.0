# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/common/tutorial/component_description_model.py
from frameworks.wulf import ViewModel

class ComponentDescriptionModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(ComponentDescriptionModel, self).__init__(properties=properties, commands=commands)
        return

    def getViewId(self):
        return self._getString(0)

    def setViewId(self, value):
        self._setString(0, value)
        return

    def getComponentId(self):
        return self._getString(1)

    def setComponentId(self, value):
        self._setString(1, value)
        return

    def getPath(self):
        return self._getString(2)

    def setPath(self, value):
        self._setString(2, value)
        return

    def _initialize(self):
        super(ComponentDescriptionModel, self)._initialize()
        self._addStringProperty('viewId', '')
        self._addStringProperty('componentId', '')
        self._addStringProperty('path', '')
        return
