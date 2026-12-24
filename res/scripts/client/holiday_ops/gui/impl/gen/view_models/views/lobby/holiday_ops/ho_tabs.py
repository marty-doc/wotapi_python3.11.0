# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/ho_tabs.py
from enum import Enum
from frameworks.wulf import ViewModel

class ChallengeViewTabs(Enum):
    TOURNAMENT = 'tournament'
    TOURNAMENTCOMPLETED = 'tournamentCompleted'
    GUESTA = 'guestA'
    HEADQUARTERS = 'headquarters'
    SACKOWNER = 'sackOwner'


class GladeViewTabs(Enum):
    TOWN = 'Town'
    FIR = 'Fir'
    FAIR = 'Fair'
    INSTALLATION = 'Installation'
    RESOURCES = 'Resources'


class FriendGladeViewTabs(Enum):
    TOWN = 'FriendTown'
    FIR = 'FriendFir'
    FAIR = 'FriendFair'
    INSTALLATION = 'FriendInstallation'
    RESOURCES = 'FriendResources'


class HoTabs(ViewModel):
    __slots__ = ()

    def __init__(self, properties=0, commands=0):
        super(HoTabs, self).__init__(properties=properties, commands=commands)
        return

    def _initialize(self):
        super(HoTabs, self)._initialize()
        return
