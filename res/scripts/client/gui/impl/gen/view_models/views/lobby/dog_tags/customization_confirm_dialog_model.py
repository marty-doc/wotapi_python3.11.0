# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/dog_tags/customization_confirm_dialog_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen.view_models.views.lobby.dog_tags.dt_dog_tag import DtDogTag

class CustomizationConfirmDialogModel(ViewModel):
    __slots__ = ('onClose', 'onDiscard', 'onConfirm')

    def __init__(self, properties=1, commands=3):
        super(CustomizationConfirmDialogModel, self).__init__(properties=properties, commands=commands)
        return

    @property
    def equippedDogTag(self):
        return self._getViewModel(0)

    @staticmethod
    def getEquippedDogTagType():
        return DtDogTag

    def _initialize(self):
        super(CustomizationConfirmDialogModel, self)._initialize()
        self._addViewModelProperty('equippedDogTag', DtDogTag())
        self.onClose = self._addCommand('onClose')
        self.onDiscard = self._addCommand('onDiscard')
        self.onConfirm = self._addCommand('onConfirm')
        return
