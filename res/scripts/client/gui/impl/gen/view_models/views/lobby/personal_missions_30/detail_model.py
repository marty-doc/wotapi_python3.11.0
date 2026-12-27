# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/personal_missions_30/detail_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class DetailStatus(Enum):
    DONE = 'done'
    IN_PROGRESS = 'inProgress'
    NOT_RECEIVED = 'notReceived'
    DEFAULT = 'default'


class DetailModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=5, commands=0):
        super(DetailModel, self).__init__(properties=properties, commands=commands)
        return

    def getStatus(self):
        return DetailStatus(self._getString(0))

    def setStatus(self, value):
        self._setString(0, value.value)
        return

    def getId(self):
        return self._getString(1)

    def setId(self, value):
        self._setString(1, value)
        return

    def getEarnedPoint(self):
        return self._getNumber(2)

    def setEarnedPoint(self, value):
        self._setNumber(2, value)
        return

    def getHasAssemblingVideo(self):
        return self._getBool(3)

    def setHasAssemblingVideo(self, value):
        self._setBool(3, value)
        return

    def getMaxPoint(self):
        return self._getNumber(4)

    def setMaxPoint(self, value):
        self._setNumber(4, value)
        return

    def _initialize(self):
        super(DetailModel, self)._initialize()
        self._addStringProperty('status')
        self._addStringProperty('id', '')
        self._addNumberProperty('earnedPoint', 0)
        self._addBoolProperty('hasAssemblingVideo', False)
        self._addNumberProperty('maxPoint', 0)
        return
