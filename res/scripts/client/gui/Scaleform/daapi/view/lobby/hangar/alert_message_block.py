# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/hangar/alert_message_block.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.meta.AlertMessageBlockMeta import AlertMessageBlockMeta

class AlertMessageBlock(AlertMessageBlockMeta):

    def __init__(self):
        super(AlertMessageBlock, self).__init__()
        self.__onBtnClickCallback = None
        self.__onBlockClickCallback = None
        return

    def update(self, alertMsgData, callbacks=None):
        callbacks = callbacks or {}
        self.__onBtnClickCallback = callbacks.get('onButtonClick')
        self.__onBlockClickCallback = callbacks.get('onBlockClick')
        self.as_setDataS(alertMsgData)
        return

    def onBlockClick(self):
        if self.__onBlockClickCallback:
            self.__onBlockClickCallback()
        return

    def onButtonClick(self):
        if self.__onBtnClickCallback:
            self.__onBtnClickCallback()
        return

    def _dispose(self):
        super(AlertMessageBlock, self)._dispose()
        self.__onBtnClickCallback = None
        self.__onBlockClickCallback = None
        return
