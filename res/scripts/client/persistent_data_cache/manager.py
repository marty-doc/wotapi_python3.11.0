# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/persistent_data_cache/manager.py
from __future__ import absolute_import
import BigWorld, wg_async
from helpers import ExitCode
from persistent_data_cache_common.manager import ForceCreatingPDCManager

class ClientForceCreatingPDCManager(ForceCreatingPDCManager):
    __slots__ = ()

    @wg_async.wg_async
    def _start(self):
        super(ClientForceCreatingPDCManager, self)._start()
        saved = yield wg_async.wg_await(self.save())
        if not saved:
            self._logger.error("Couldn't create cache!")
        BigWorld.quitWithExitCode(ExitCode.SUCCESS if saved else ExitCode.FAILED)
        return
