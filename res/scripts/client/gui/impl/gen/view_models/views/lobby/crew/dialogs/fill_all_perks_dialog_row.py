# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/fill_all_perks_dialog_row.py
from frameworks.wulf import Array, ViewModel

class FillAllPerksDialogRow(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(FillAllPerksDialogRow, self).__init__(properties=properties, commands=commands)
        return

    def getRole(self):
        return self._getString(0)

    def setRole(self, value):
        self._setString(0, value)
        return

    def getSkills(self):
        return self._getArray(1)

    def setSkills(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getSkillsType():
        return unicode

    def _initialize(self):
        super(FillAllPerksDialogRow, self)._initialize()
        self._addStringProperty('role', '')
        self._addArrayProperty('skills', Array())
        return
