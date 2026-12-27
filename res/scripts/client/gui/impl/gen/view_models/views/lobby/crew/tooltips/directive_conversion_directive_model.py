# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/tooltips/directive_conversion_directive_model.py
from frameworks.wulf import ViewModel

class DirectiveConversionDirectiveModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(DirectiveConversionDirectiveModel, self).__init__(properties=properties, commands=commands)
        return

    def getIcon(self):
        return self._getString(0)

    def setIcon(self, value):
        self._setString(0, value)
        return

    def getUserName(self):
        return self._getString(1)

    def setUserName(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(DirectiveConversionDirectiveModel, self)._initialize()
        self._addStringProperty('icon', '')
        self._addStringProperty('userName', '')
        return
