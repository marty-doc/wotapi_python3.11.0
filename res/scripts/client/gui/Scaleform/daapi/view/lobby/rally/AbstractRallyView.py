# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/rally/AbstractRallyView.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.meta.AbstractRallyViewMeta import AbstractRallyViewMeta

class AbstractRallyView(AbstractRallyViewMeta):

    def __init__(self):
        super(AbstractRallyView, self).__init__()
        self.isMinimising = False
        return

    def setData(self, initialData):
        return
