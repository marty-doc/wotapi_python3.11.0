# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/game_control/blur_controller.py
from __future__ import absolute_import
import logging
from gui.doc_loaders.blur_loader import readBlurSettings
from gui.shared.view_helpers.blur_manager import BlurManager, BlurEffect
from skeletons.gui.game_control import IBlurController
_logger = logging.getLogger(__name__)

class BlurController(IBlurController):

    def __init__(self):
        super(BlurController, self).__init__()
        self._settings = {}
        self._manager = None
        return

    def init(self):
        self._settings = readBlurSettings()
        self._manager = BlurManager()
        return

    def fini(self):
        self._settings.clear()
        self._manager.fini()
        self._manager = None
        return

    def onAccountBecomeNonPlayer(self):
        self._manager.clear()
        return

    def getSettingsByAlias(self, alias):
        settings = self._settings.get(alias)
        if settings is None:
            _logger.warning('No blur settings are defined for %s', alias)
            return
        else:
            return settings

    def createBlur(self, config):
        return BlurEffect(self._manager, config)
