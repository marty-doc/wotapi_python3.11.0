# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/appearance_cache_ctrls/comp7_appearance_cache_ctrl.py
from __future__ import absolute_import
import logging
from future.utils import viewitems
from gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl import DefaultAppearanceCacheController
_logger = logging.getLogger(__name__)

class Comp7AppearanceCacheController(DefaultAppearanceCacheController):

    def __init__(self, setup):
        super(Comp7AppearanceCacheController, self).__init__(setup)
        self.__pendingReloads = {}
        return

    def stopControl(self):
        self.__pendingReloads.clear()
        super(Comp7AppearanceCacheController, self).stopControl()
        return

    def arenaLoadCompleted(self):
        super(Comp7AppearanceCacheController, self).arenaLoadCompleted()
        for vId, args in viewitems(self.__pendingReloads):
            self.reloadAppearance(vId, *args)

        self.__pendingReloads.clear()
        return

    def reloadAppearance(self, vId, vInfo, callback=None, strCD=None, oldStrCD=None):
        if not self._spaceLoaded:
            self.__pendingReloads[vId] = (
             vInfo, callback, strCD)
            _logger.info('Appearance reload was suspended. vId=%s; vInfo=%s', vId, vInfo._asdict())
            return None
        else:
            return super(Comp7AppearanceCacheController, self).reloadAppearance(vId, vInfo, callback, strCD, oldStrCD)
