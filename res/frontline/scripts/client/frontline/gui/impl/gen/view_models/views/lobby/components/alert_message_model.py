# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/components/alert_message_model.py
from frameworks.wulf import ViewModel

class AlertMessageModel(ViewModel):
    __slots__ = ('onClick', )

    def __init__(self, properties=2, commands=1):
        super(AlertMessageModel, self).__init__(properties=properties, commands=commands)
        return

    def getMessage(self):
        return self._getString(0)

    def setMessage(self, value):
        self._setString(0, value)
        return

    def getButtonLabel(self):
        return self._getString(1)

    def setButtonLabel(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(AlertMessageModel, self)._initialize()
        self._addStringProperty('message', '')
        self._addStringProperty('buttonLabel', '')
        self.onClick = self._addCommand('onClick')
        return
