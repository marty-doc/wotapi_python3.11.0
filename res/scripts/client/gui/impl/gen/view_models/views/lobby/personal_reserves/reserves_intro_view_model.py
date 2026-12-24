# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/personal_reserves/reserves_intro_view_model.py
from frameworks.wulf import ViewModel

class ReservesIntroViewModel(ViewModel):
    __slots__ = ('onClose', 'onDetailsClicked')

    def __init__(self, properties=0, commands=2):
        super(ReservesIntroViewModel, self).__init__(properties=properties, commands=commands)
        return

    def _initialize(self):
        super(ReservesIntroViewModel, self)._initialize()
        self.onClose = self._addCommand('onClose')
        self.onDetailsClicked = self._addCommand('onDetailsClicked')
        return
