# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/platoon/no_bonus_placeholder_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class NoBonusPlaceholderModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(NoBonusPlaceholderModel, self).__init__(properties=properties, commands=commands)
        return

    def getText(self):
        return self._getResource(0)

    def setText(self, value):
        self._setResource(0, value)
        return

    def getIcon(self):
        return self._getResource(1)

    def setIcon(self, value):
        self._setResource(1, value)
        return

    def _initialize(self):
        super(NoBonusPlaceholderModel, self)._initialize()
        self._addResourceProperty('text', R.invalid())
        self._addResourceProperty('icon', R.invalid())
        return
