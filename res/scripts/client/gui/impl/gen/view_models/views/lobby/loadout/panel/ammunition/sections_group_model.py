# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/loadout/panel/ammunition/sections_group_model.py
from frameworks.wulf import Array, ViewModel
from gui.impl.gen.view_models.views.lobby.loadout.panel.ammunition.section_model import SectionModel

class SectionsGroupModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(SectionsGroupModel, self).__init__(properties=properties, commands=commands)
        return

    def getId(self):
        return self._getString(0)

    def setId(self, value):
        self._setString(0, value)
        return

    def getSections(self):
        return self._getArray(1)

    def setSections(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getSectionsType():
        return SectionModel

    def _initialize(self):
        super(SectionsGroupModel, self)._initialize()
        self._addStringProperty('id', '')
        self._addArrayProperty('sections', Array())
        return
