# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/gui/prebattle_hints/controller.py
from __future__ import absolute_import
import typing
if typing.TYPE_CHECKING:
    from hints_common.prebattle.schemas import BaseHintModel

class IPrebattleHintsController(object):

    def fini(self):
        raise NotImplementedError
        return

    def isEnabled(self):
        raise NotImplementedError
        return

    def isEnabledForCurrentBattleSession(self):
        raise NotImplementedError
        return

    def addControlStrategy(self, arenaBonusType, strategy):
        raise NotImplementedError
        return

    def removeControlStrategy(self, arenaBonusType):
        raise NotImplementedError
        return

    def onShowHintsWindowSuccess(self, hint):
        raise NotImplementedError
        return


class IPrebattleHintsControlStrategy(object):

    def hasHintToShow(self, arenaBonusType):
        raise NotImplementedError
        return

    def getHintToShow(self, arenaBonusType):
        raise NotImplementedError
        return

    def onShowHintsWindowSuccess(self, hint):
        raise NotImplementedError
        return
