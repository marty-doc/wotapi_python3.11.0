# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: one_time_gift/scripts/client/one_time_gift/gui/shared/hide_tooltips.py
from __future__ import absolute_import
from frameworks.wulf import WindowFlags
from helpers import dependency
from skeletons.gui.app_loader import IAppLoader
from skeletons.gui.impl import IGuiLoader

@dependency.replace_none_kwargs(appLoader=IAppLoader, guiLoader=IGuiLoader)
def hideTooltips(appLoader=None, guiLoader=None):
    appLoader.getApp().getToolTipMgr().hide()

    def predicate(window):
        return window.windowFlags & WindowFlags.WINDOW_TYPE_MASK == WindowFlags.TOOLTIP

    windows = guiLoader.windowsManager.findWindows(predicate)
    for window in windows:
        window.destroy()

    return
