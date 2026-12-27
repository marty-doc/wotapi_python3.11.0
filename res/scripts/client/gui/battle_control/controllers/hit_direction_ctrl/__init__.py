# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/battle_control/controllers/hit_direction_ctrl/__init__.py
from __future__ import absolute_import
from gui.battle_control.controllers.hit_direction_ctrl.base import HitType, IHitIndicator
from gui.battle_control.controllers.hit_direction_ctrl.ctrl import HitDirectionControllerPlayer, HitDirectionController
from gui.shared.system_factory import collectHitDirectionController
__all__ = ('HitType', 'IHitIndicator', 'createHitDirectionController')

def createHitDirectionController(setup):
    hitDirectionControllerType, hitDirectionControllerPlayerType = collectHitDirectionController(setup.arenaVisitor.gui.guiType, HitDirectionController, HitDirectionControllerPlayer)
    if setup.isReplayPlaying:
        return hitDirectionControllerPlayerType(setup)
    return hitDirectionControllerType(setup)
