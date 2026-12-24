# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/common/tutorial/view_description_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.common.tutorial.component_description_model import ComponentDescriptionModel

class ViewDescriptionModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(ViewDescriptionModel, self).__init__(properties=properties, commands=commands)
        return

    def getViewId(self):
        return self._getString(0)

    def setViewId(self, value):
        self._setString(0, value)
        return

    def getComponents(self):
        return self._getArray(1)

    def setComponents(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getComponentsType():
        return ComponentDescriptionModel

    def _initialize(self):
        super(ViewDescriptionModel, self)._initialize()
        self._addStringProperty('viewId', '')
        self._addArrayProperty('components', Array())
        return
