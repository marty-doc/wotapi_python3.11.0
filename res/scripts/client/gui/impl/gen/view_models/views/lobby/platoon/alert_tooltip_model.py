# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/platoon/alert_tooltip_model.py
from frameworks.wulf import ViewModel

class AlertTooltipModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(AlertTooltipModel, self).__init__(properties=properties, commands=commands)
        return

    def getHeader(self):
        return self._getString(0)

    def setHeader(self, value):
        self._setString(0, value)
        return

    def getBody(self):
        return self._getString(1)

    def setBody(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(AlertTooltipModel, self)._initialize()
        self._addStringProperty('header', '')
        self._addStringProperty('body', '')
        return
