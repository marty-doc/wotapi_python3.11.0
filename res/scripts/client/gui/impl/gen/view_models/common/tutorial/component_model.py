# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/common/tutorial/component_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen.view_models.common.tutorial.rect_model import RectModel

class ComponentModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(ComponentModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def rect(self):
        return self._getViewModel(0)

    @staticmethod
    def getRectType():
        return RectModel

    def getViewId(self):
        return self._getString(1)

    def setViewId(self, value):
        self._setString(1, value)
        return

    def getComponentId(self):
        return self._getString(2)

    def setComponentId(self, value):
        self._setString(2, value)
        return

    def _initialize(self):
        super(ComponentModel, self)._initialize()
        self._addViewModelProperty('rect', RectModel())
        self._addStringProperty('viewId', '')
        self._addStringProperty('componentId', '')
        return
