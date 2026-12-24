# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/books_list_component_model.py
from frameworks.wulf import Array
from gui.impl.gen.view_models.views.lobby.crew.components.component_base_model import ComponentBaseModel
from gui.impl.gen.view_models.views.lobby.crew.quick_training.training_book_model import TrainingBookModel

class BooksListComponentModel(ComponentBaseModel):
    __slots__ = ('buy', 'select', 'mouseEnter', 'openPostProgression')

    def __init__(self, properties=2, commands=4):
        super(BooksListComponentModel, self).__init__(properties=properties, commands=commands)
        return

    def getItems(self):
        return self._getArray(1)

    def setItems(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getItemsType():
        return TrainingBookModel

    def _initialize(self):
        super(BooksListComponentModel, self)._initialize()
        self._addArrayProperty('items', Array())
        self.buy = self._addCommand('buy')
        self.select = self._addCommand('select')
        self.mouseEnter = self._addCommand('mouseEnter')
        self.openPostProgression = self._addCommand('openPostProgression')
        return
