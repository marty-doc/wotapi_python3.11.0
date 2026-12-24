# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/skeletons/ls_global_chat_controller.py
from __future__ import absolute_import
from skeletons.gui.game_control import IGameController

class ILSGlobalChatController(IGameController):

    def isEnabled(self):
        raise NotImplementedError
        return


class ILSDifficultyChatController(IGameController):

    def isEnabled(self):
        raise NotImplementedError
        return
