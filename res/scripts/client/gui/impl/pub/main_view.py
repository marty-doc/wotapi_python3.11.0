# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/pub/main_view.py
from __future__ import absolute_import
from frameworks.wulf import ViewFlags, ViewSettings, ViewModel
from gui.impl.pub import ViewImpl

class MainView(ViewImpl):
    __slots__ = ()

    def __init__(self, entryID):
        super(MainView, self).__init__(ViewSettings(entryID, ViewFlags.MAIN_VIEW, ViewModel()))
        return
