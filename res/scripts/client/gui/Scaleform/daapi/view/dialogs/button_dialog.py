# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/dialogs/button_dialog.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.dialogs.SimpleDialog import SimpleDialog

class ButtonDialog(SimpleDialog):

    def _callHandler(self, buttonID, **kwargs):
        if self._handler is not None:
            self._handler(buttonID)
            self._isProcessed = True
        return
