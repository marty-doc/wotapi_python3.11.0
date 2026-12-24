# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch_progression/scripts/client/GrinchProgressionAccountComponent.py
from __future__ import absolute_import
from BaseAccountExtensionComponent import BaseAccountExtensionComponent
from grinch_progression_common.grinch_progression_account_commands import CMD_GP_OPEN_STEP, CMD_GP_RESET_REWARDS

class GrinchProgressionAccountComponent(BaseAccountExtensionComponent):

    def openStep(self, chapterID, stepID, callback=None):
        if callback is not None:
            proxy = lambda requestID, resultID, errorStr, ext: callback(resultID, errorStr, ext)
        else:
            proxy = None
        self.account._doCmdInt2(CMD_GP_OPEN_STEP, chapterID, stepID, proxy)
        return

    def resetProgression(self, callback=None):
        self.account._doCmdNoArgs(CMD_GP_RESET_REWARDS, None)
        return
