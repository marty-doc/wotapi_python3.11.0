# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/messenger/formatters/battle_results_formatters.py
from __future__ import absolute_import
from adisp import adisp_async, adisp_process
from fun_random.gui.shared.fun_system_factory import collectBattleResultsMessageSubFormatter
from messenger.formatters.service_channel import WaitItemsSyncFormatter, BattleResultsFormatter
from messenger.formatters.service_channel_helpers import MessageData

class FunBattleResultsFormatter(WaitItemsSyncFormatter):

    @adisp_async
    @adisp_process
    def format(self, message, callback):
        isSynced = yield self._waitForSyncItems()
        if message.data and isSynced:
            battleResults = message.data
            arenaGuiType = battleResults.get('guiType')
            subFormatterCls = collectBattleResultsMessageSubFormatter(arenaGuiType)
            if subFormatterCls is not None:
                messages = yield subFormatterCls().format(message)
                callback(messages)
            else:
                callback([MessageData(None, None)])
        else:
            callback([MessageData(None, None)])
        return


class FunRandomBattleResultsSubFormatter(BattleResultsFormatter):
    pass
