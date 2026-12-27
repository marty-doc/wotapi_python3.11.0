# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/advertising_view_model.py
from frameworks.wulf import ViewModel

class AdvertisingViewModel(ViewModel):
    __slots__ = ('onClose', 'onSubmit')

    def __init__(self, properties=0, commands=2):
        super(AdvertisingViewModel, self).__init__(properties=properties, commands=commands)
        return

    def _initialize(self):
        super(AdvertisingViewModel, self)._initialize()
        self.onClose = self._addCommand('onClose')
        self.onSubmit = self._addCommand('onSubmit')
        return
