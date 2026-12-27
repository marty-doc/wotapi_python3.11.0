# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_template_param_view_model.py
from frameworks.wulf import ViewModel

class DialogTemplateParamViewModel(ViewModel):
    __slots__ = ('onAction', 'onClose')

    def __init__(self, properties=2, commands=2):
        super(DialogTemplateParamViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return self._getString(0)

    def setType(self, value):
        self._setString(0, value)
        return

    def getParams(self):
        return self._getString(1)

    def setParams(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(DialogTemplateParamViewModel, self)._initialize()
        self._addStringProperty('type', '')
        self._addStringProperty('params', '{}')
        self.onAction = self._addCommand('onAction')
        self.onClose = self._addCommand('onClose')
        return
