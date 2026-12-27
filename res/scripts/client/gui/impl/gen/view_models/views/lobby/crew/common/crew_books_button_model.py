# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_books_button_model.py
from gui.impl.gen.view_models.views.lobby.crew.common.button_model import ButtonModel

class CrewBooksButtonModel(ButtonModel):
    __slots__ = ()

    def __init__(self, properties=5, commands=0):
        super(CrewBooksButtonModel, self).__init__(properties=properties, commands=commands)
        return

    def getTotalAmount(self):
        return self._getNumber(1)

    def setTotalAmount(self, value):
        self._setNumber(1, value)
        return

    def getNewAmount(self):
        return self._getString(2)

    def setNewAmount(self, value):
        self._setString(2, value)
        return

    def getHasDiscount(self):
        return self._getBool(3)

    def setHasDiscount(self, value):
        self._setBool(3, value)
        return

    def getIsDisabled(self):
        return self._getBool(4)

    def setIsDisabled(self, value):
        self._setBool(4, value)
        return

    def _initialize(self):
        super(CrewBooksButtonModel, self)._initialize()
        self._addNumberProperty('totalAmount', 0)
        self._addStringProperty('newAmount', '')
        self._addBoolProperty('hasDiscount', False)
        self._addBoolProperty('isDisabled', False)
        return
