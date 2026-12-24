# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/account_completion/common/base_field_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class BaseFieldModel(ViewModel):
    __slots__ = ('onChange', 'onLostFocus')

    def __init__(self, properties=4, commands=2):
        super(BaseFieldModel, self).__init__(properties=properties, commands=commands)
        return

    def getName(self):
        return self._getResource(0)

    def setName(self, value):
        self._setResource(0, value)
        return

    def getValue(self):
        return self._getString(1)

    def setValue(self, value):
        self._setString(1, value)
        return

    def getErrorMessage(self):
        return self._getString(2)

    def setErrorMessage(self, value):
        self._setString(2, value)
        return

    def getPlaceholder(self):
        return self._getString(3)

    def setPlaceholder(self, value):
        self._setString(3, value)
        return

    def _initialize(self):
        super(BaseFieldModel, self)._initialize()
        self._addResourceProperty('name', R.invalid())
        self._addStringProperty('value', '')
        self._addStringProperty('errorMessage', '')
        self._addStringProperty('placeholder', '')
        self.onChange = self._addCommand('onChange')
        self.onLostFocus = self._addCommand('onLostFocus')
        return
