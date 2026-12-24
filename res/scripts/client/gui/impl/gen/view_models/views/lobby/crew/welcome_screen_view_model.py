# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/welcome_screen_view_model.py
from frameworks.wulf import ViewModel

class WelcomeScreenViewModel(ViewModel):
    __slots__ = ('onClose', )

    def __init__(self, properties=0, commands=1):
        super(WelcomeScreenViewModel, self).__init__(properties=properties, commands=commands)
        return

    def _initialize(self):
        super(WelcomeScreenViewModel, self)._initialize()
        self.onClose = self._addCommand('onClose')
        return
