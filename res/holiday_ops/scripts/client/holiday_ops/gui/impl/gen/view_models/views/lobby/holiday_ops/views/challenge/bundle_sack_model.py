# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/bundle_sack_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class SackState(Enum):
    AVAILABLE = 'available'
    RECEIVED = 'received'
    LOCKED = 'locked'


class BundleSackModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=2, commands=0):
        super(BundleSackModel, self).__init__(properties=properties, commands=commands)
        return

    def getBundleType(self):
        return self._getString(0)

    def setBundleType(self, value):
        self._setString(0, value)
        return

    def getSackState(self):
        return SackState(self._getString(1))

    def setSackState(self, value):
        self._setString(1, value.value)
        return

    def _initialize(self):
        super(BundleSackModel, self)._initialize()
        self._addStringProperty('bundleType', '')
        self._addStringProperty('sackState')
        return
