# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/helpers/DevHotkeysController.py
from __future__ import absolute_import
import os, subprocess, Keys

def handleKeyEvent(event):
    if event.isShiftDown() and event.isCtrlDown() and event.isAltDown() and event.isKeyDown() and not event.isRepeatedEvent():
        if event.key == Keys.KEY_P:
            subprocess.Popen([os.getcwd() + './../tools/PixelsHunter/PixelsHunter.exe', str(os.getpid())])
            __runSizeManager()
        elif event.key == Keys.KEY_S:
            __runSizeManager()
    return


def __runSizeManager():
    from development.as_tools.change_window_size_manager import g_change_manager as m
    m.start()
    return
