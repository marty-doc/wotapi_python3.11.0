# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_help_view_model.py
from enum import Enum
from frameworks.wulf import ViewModel

class MapTypeEnum(Enum):
    GIFTDEFEND = '227_gift_defend'
    LASTGIFTSTANDING = '229_last_gift_standing_improved'


class GrinchHelpViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(GrinchHelpViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getType(self):
        return MapTypeEnum(self._getString(0))

    def setType(self, value):
        self._setString(0, value.value)
        return

    def _initialize(self):
        super(GrinchHelpViewModel, self)._initialize()
        self._addStringProperty('type', MapTypeEnum.GIFTDEFEND.value)
        return
