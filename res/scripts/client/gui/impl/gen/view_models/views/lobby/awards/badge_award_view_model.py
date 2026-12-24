# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/awards/badge_award_view_model.py
from frameworks.wulf import ViewModel

class BadgeAwardViewModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(BadgeAwardViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getBadgeId(self):
        return self._getNumber(0)

    def setBadgeId(self, value):
        self._setNumber(0, value)
        return

    def _initialize(self):
        super(BadgeAwardViewModel, self)._initialize()
        self._addNumberProperty('badgeId', 0)
        return
