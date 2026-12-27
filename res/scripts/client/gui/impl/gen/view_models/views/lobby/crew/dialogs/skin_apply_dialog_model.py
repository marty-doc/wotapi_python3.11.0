# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/skin_apply_dialog_model.py
from gui.impl.gen.view_models.views.dialogs.dialog_template_view_model import DialogTemplateViewModel

class SkinApplyDialogModel(DialogTemplateViewModel):
    __slots__ = ()

    def __init__(self, properties=7, commands=2):
        super(SkinApplyDialogModel, self).__init__(properties=properties, commands=commands)
        return

    def getDescription(self):
        return self._getString(6)

    def setDescription(self, value):
        self._setString(6, value)
        return

    def _initialize(self):
        super(SkinApplyDialogModel, self)._initialize()
        self._addStringProperty('description', '')
        return
