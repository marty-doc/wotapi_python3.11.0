# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/browser_view_model.py
from gui.impl.gen.view_models.common.browser_model import BrowserModel

class BrowserViewModel(BrowserModel):
    __slots__ = ('onClose', )

    def __init__(self, properties=8, commands=5):
        super(BrowserViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsClosable(self):
        return self._getBool(7)

    def setIsClosable(self, value):
        self._setBool(7, value)
        return

    def _initialize(self):
        super(BrowserViewModel, self)._initialize()
        self._addBoolProperty('isClosable', False)
        self.onClose = self._addCommand('onClose')
        return
