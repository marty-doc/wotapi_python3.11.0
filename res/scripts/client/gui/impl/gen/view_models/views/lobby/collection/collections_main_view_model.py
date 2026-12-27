# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/collection/collections_main_view_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.collection.collection_model import CollectionModel

class CollectionsMainViewModel(ViewModel):
    __slots__ = ('onOpenCollection', 'onClose', 'setCompletionWasShown', 'onSetNewCollectionShown')

    def __init__(self, properties=2, commands=4):
        super(CollectionsMainViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getIsViewActive(self):
        return self._getBool(0)

    def setIsViewActive(self, value):
        self._setBool(0, value)
        return

    def getCollections(self):
        return self._getArray(1)

    def setCollections(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getCollectionsType():
        return CollectionModel

    def _initialize(self):
        super(CollectionsMainViewModel, self)._initialize()
        self._addBoolProperty('isViewActive', False)
        self._addArrayProperty('collections', Array())
        self.onOpenCollection = self._addCommand('onOpenCollection')
        self.onClose = self._addCommand('onClose')
        self.setCompletionWasShown = self._addCommand('setCompletionWasShown')
        self.onSetNewCollectionShown = self._addCommand('onSetNewCollectionShown')
        return
