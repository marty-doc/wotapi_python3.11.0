# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/uilogging/constants.py
from __future__ import absolute_import
from enum import Enum
DEFAULT_LOGGER_NAME = 'UI_LOG'

class LogLevels(object):
    NOTSET = 0
    DEBUG = 10
    INFO = 20
    WARNING = 30


class CommonLogActions(str, Enum):
    CLICK = 'click'
    KEYDOWN = 'keydown'


class InputLogActions(str, Enum):
    TRIGGERED = 'inputTriggered'
