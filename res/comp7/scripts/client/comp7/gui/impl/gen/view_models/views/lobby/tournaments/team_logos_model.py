# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tournaments/team_logos_model.py
from frameworks.wulf import ViewModel

class TeamLogosModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=4, commands=0):
        super(TeamLogosModel, self).__init__(properties=properties, commands=commands)
        return

    def getX48(self):
        return self._getString(0)

    def setX48(self, value):
        self._setString(0, value)
        return

    def getX86(self):
        return self._getString(1)

    def setX86(self, value):
        self._setString(1, value)
        return

    def getX260(self):
        return self._getString(2)

    def setX260(self, value):
        self._setString(2, value)
        return

    def getX522(self):
        return self._getString(3)

    def setX522(self, value):
        self._setString(3, value)
        return

    def _initialize(self):
        super(TeamLogosModel, self)._initialize()
        self._addStringProperty('x48', '')
        self._addStringProperty('x86', '')
        self._addStringProperty('x260', '')
        self._addStringProperty('x522', '')
        return
