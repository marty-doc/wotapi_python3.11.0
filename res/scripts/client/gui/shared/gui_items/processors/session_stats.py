# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/shared/gui_items/processors/session_stats.py
from __future__ import absolute_import
import logging, BigWorld
from gui.shared.gui_items.processors import Processor, makeI18nError
_logger = logging.getLogger(__name__)

class ResetSessionStatsProcessor(Processor):

    def _errorHandler(self, code, errStr='', ctx=None):
        defaultKey = 'session_stats/reset/server_error'
        return makeI18nError(('/').join((defaultKey, errStr)), defaultKey)

    def _request(self, callback):
        _logger.debug('Make server request to reset session stats')
        BigWorld.player().sessionStats.resetStats((lambda code, errStr, ext: self._response(code, callback, ctx=ext, errStr=errStr)))
        return
