# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: server_side_replay/scripts/client/ServerSideReplayPersonality.py
from __future__ import absolute_import
from debug_utils import LOG_DEBUG
from server_side_replay.gui.Scaleform import registerMainMenuEntries

def preInit():
    registerMainMenuEntries()
    return


def init():
    LOG_DEBUG('init', __name__)
    return


def start():
    return


def fini():
    return
