# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/dialogs/dialog_base_focus_view_model.py
from frameworks.wulf import ViewModel

class DialogBaseFocusViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(DialogBaseFocusViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getFocusedIndex(self):
        return self._getNumber(0)

    def setFocusedIndex(self, value):
        self._setNumber(0, value)
        return

    def _initialize(self):
        super(DialogBaseFocusViewModel, self)._initialize()
        self._addNumberProperty('focusedIndex', -1)
        return
