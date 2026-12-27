# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/common/format_resource_arg_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class FormatResourceArgModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(FormatResourceArgModel, self).__init__(properties=properties, commands=commands)
        return

    def getValue(self):
        return self._getResource(0)

    def setValue(self, value):
        self._setResource(0, value)
        return

    def getName(self):
        return self._getString(1)

    def setName(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(FormatResourceArgModel, self)._initialize()
        self._addResourceProperty('value', R.invalid())
        self._addStringProperty('name', '')
        return
