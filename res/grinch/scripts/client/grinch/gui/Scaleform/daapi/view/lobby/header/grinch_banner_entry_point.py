# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/gui/Scaleform/daapi/view/lobby/header/grinch_banner_entry_point.py
from __future__ import absolute_import
from grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point import GrinchBannerEntryPoint as GrinchBannerEntryPointView
from grinch.gui.Scaleform.daapi.view.meta.GrinchBannerEntryPointMeta import GrinchBannerEntryPointMeta

class GrinchBannerEntryPoint(GrinchBannerEntryPointMeta):

    def isSingle(self, value):
        if self.__view:
            self.__view.setIsSingle(value)
        return

    def _makeInjectView(self):
        self.__view = GrinchBannerEntryPointView()
        return self.__view
