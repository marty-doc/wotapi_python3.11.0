# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/genConsts/MECHANIC_WIDGET_HOTKEY_CONST.py


class MECHANIC_WIDGET_HOTKEY_CONST(object):
    NORMAL = 'normal'
    WARNING = 'warning'
    ALERT = 'alert'
    INACTIVE = 'inactive'
    INVALID_KEY = 'invalidKey'
    HOT_KEY_STATES = [NORMAL, WARNING, ALERT, INACTIVE, INVALID_KEY]
    COMMAND_ACTIVATE = 'activate'
    ALTERNATIVE_ACTIVATE = 'altActivate'
    PREPARING = 'preparing'
    CANCELLED = 'cancelled'
    SWITCH = 'switch'
    COMMANDS = [COMMAND_ACTIVATE, ALTERNATIVE_ACTIVATE, PREPARING, CANCELLED, SWITCH]
