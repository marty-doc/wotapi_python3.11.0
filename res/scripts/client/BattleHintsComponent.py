# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/BattleHintsComponent.py
from __future__ import absolute_import
import typing, logging
from BigWorld import DynamicScriptComponent
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider
_logger = logging.getLogger(__name__)
if typing.TYPE_CHECKING:
    from gui.battle_control.controllers.battle_hints.controller import BattleHintsController

class BattleHintsComponent(DynamicScriptComponent):
    sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def showHint(self, hintName, hintParams, immediately=False):
        controller = self.sessionProvider.dynamic.battleHints
        if controller:
            controller.showHint(hintName=hintName, params=dict(hintParams), immediately=immediately)
        else:
            _logger.warning('No battle hints controller on show hint call.')
        return

    def hideHint(self, hintName):
        controller = self.sessionProvider.dynamic.battleHints
        if controller:
            controller.hideHint(hintName=hintName)
        else:
            _logger.warning('No battle hints controller on hide hint call.')
        return

    def removeHint(self, hintName, hide=False):
        controller = self.sessionProvider.dynamic.battleHints
        if controller:
            controller.removeHint(hintName=hintName, hide=hide)
        else:
            _logger.warning('No battle hints controller on remove hint call.')
        return
