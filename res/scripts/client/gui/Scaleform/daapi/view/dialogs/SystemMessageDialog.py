# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/dialogs/SystemMessageDialog.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta import SystemMessageDialogMeta

class SystemMessageDialog(SystemMessageDialogMeta):

    def __init__(self, meta, handler, **kwargs):
        super(SystemMessageDialog, self).__init__()
        self.__meta = meta
        self.__handler = handler
        return

    def _populate(self):
        super(SystemMessageDialog, self)._populate()
        self.as_setInitDataS({'title': (self.__meta.getTitle()), 
           'closeBtnTitle': (self.__meta.getCancelLabel()), 
           'settings': (self.__meta.getSettings())})
        self.as_setMessageDataS(self.__meta.getMessageObject())
        return

    def onWindowClose(self):
        self.destroy()
        return

    def _dispose(self):
        if self.__handler:
            self.__handler(True)
        self.__meta.cleanUp()
        self.__meta = None
        self.__handler = None
        super(SystemMessageDialog, self)._dispose()
        return
