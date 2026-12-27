# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/attachments_set_info_model.py
from frameworks.wulf import ViewModel

class AttachmentsSetInfoModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(AttachmentsSetInfoModel, self).__init__(properties=properties, commands=commands)
        return

    def getAttachmentsSetName(self):
        return self._getString(0)

    def setAttachmentsSetName(self, value):
        self._setString(0, value)
        return

    def _initialize(self):
        super(AttachmentsSetInfoModel, self)._initialize()
        self._addStringProperty('attachmentsSetName', '')
        return
