# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/document_change_dialog_model.py
from frameworks.wulf import Array
from gui.impl.gen.view_models.views.dialogs.dialog_template_view_model import DialogTemplateViewModel

class DocumentChangeDialogModel(DialogTemplateViewModel):
    __slots__ = ('onChangeFirstName', 'onChangeLastName')

    def __init__(self, properties=10, commands=4):
        super(DocumentChangeDialogModel, self).__init__(properties=properties, commands=commands)
        return

    def getFirstNameIndex(self):
        return self._getNumber(6)

    def setFirstNameIndex(self, value):
        self._setNumber(6, value)
        return

    def getLastNameIndex(self):
        return self._getNumber(7)

    def setLastNameIndex(self, value):
        self._setNumber(7, value)
        return

    def getFirstNameList(self):
        return self._getArray(8)

    def setFirstNameList(self, value):
        self._setArray(8, value)
        return

    @staticmethod
    def getFirstNameListType():
        return unicode

    def getLastNameList(self):
        return self._getArray(9)

    def setLastNameList(self, value):
        self._setArray(9, value)
        return

    @staticmethod
    def getLastNameListType():
        return unicode

    def _initialize(self):
        super(DocumentChangeDialogModel, self)._initialize()
        self._addNumberProperty('firstNameIndex', 0)
        self._addNumberProperty('lastNameIndex', 0)
        self._addArrayProperty('firstNameList', Array())
        self._addArrayProperty('lastNameList', Array())
        self.onChangeFirstName = self._addCommand('onChangeFirstName')
        self.onChangeLastName = self._addCommand('onChangeLastName')
        return
