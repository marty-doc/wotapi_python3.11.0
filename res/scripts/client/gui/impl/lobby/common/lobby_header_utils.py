# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/common/lobby_header_utils.py
from __future__ import absolute_import
HEADER_BUTTONS_COUNTERS_CHANGED_EVENT = 'lobbyHeaderButtonsCountersChanged'
_EXT_FIGHT_BUTTON_TOOLTIP_GETTERS = []

def registerFightButtonTooltipGetter(getter):
    _EXT_FIGHT_BUTTON_TOOLTIP_GETTERS.append(getter)
    return


def findExtensionTooltip(pValidation):
    for getter in _EXT_FIGHT_BUTTON_TOOLTIP_GETTERS:
        tooltip = getter(pValidation)
        if tooltip is not None:
            return tooltip

    return
