# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/ui_kit/vehicle_action_btn_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class VehicleActionBtnModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=3, commands=0):
        super(VehicleActionBtnModel, self).__init__(properties=properties, commands=commands)
        return

    def getImage(self):
        return self._getResource(0)

    def setImage(self, value):
        self._setResource(0, value)
        return

    def getText(self):
        return self._getString(1)

    def setText(self, value):
        self._setString(1, value)
        return

    def getVisible(self):
        return self._getBool(2)

    def setVisible(self, value):
        self._setBool(2, value)
        return

    def _initialize(self):
        super(VehicleActionBtnModel, self)._initialize()
        self._addResourceProperty('image', R.invalid())
        self._addStringProperty('text', '')
        self._addBoolProperty('visible', False)
        return
