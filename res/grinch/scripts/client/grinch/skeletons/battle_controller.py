# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/skeletons/battle_controller.py
from __future__ import absolute_import
import typing
from skeletons.gui.game_control import IGameController
if typing.TYPE_CHECKING:
    from typing import Dict, Optional
    from Event import Event
    from grinch.gui.prebattle_hints.random_prb_hints import GrinchPrbRandomHintManager

class IGrinchController(IGameController):
    onPrimeTimeStatusUpdated = None
    onSeasonStatusUpdated = None
    onConfigChanged = None

    @property
    def prbHintManager(self):
        return

    def isEnabled(self):
        raise NotImplementedError
        return

    def isAvailable(self):
        raise NotImplementedError
        return

    def isEventPrbActive(self):
        raise NotImplementedError
        return

    def isFrozen(self):
        raise NotImplementedError
        return

    def getConfig(self):
        raise NotImplementedError
        return

    def selectMode(self):
        raise NotImplementedError
        return

    def selectRandomMode(self):
        raise NotImplementedError
        return

    def getSquadConfig(self):
        raise NotImplementedError
        return

    def getEndDate(self):
        raise NotImplementedError
        return

    def getStartDate(self):
        raise NotImplementedError
        return
