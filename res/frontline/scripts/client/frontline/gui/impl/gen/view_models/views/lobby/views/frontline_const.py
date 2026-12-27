# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/frontline_const.py
from enum import Enum
from frameworks.wulf import ViewModel

class FrontlineState(Enum):
    ANNOUNCE = 'announce'
    ACTIVE = 'active'
    FINISHED = 'finished'
    FROZEN = 'frozen'
    INTRO = 'intro'


class FrontlineConst(ViewModel):
    __slots__ = ()
    BATTLE_ABILITIES = 'battleAbilities'

    def __init__(self, properties=0, commands=0):
        super(FrontlineConst, self).__init__(properties=properties, commands=commands)
        return

    def _initialize(self):
        super(FrontlineConst, self)._initialize()
        return
