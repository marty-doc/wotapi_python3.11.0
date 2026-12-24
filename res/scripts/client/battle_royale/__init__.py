# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/__init__.py
from __future__ import absolute_import
from chat_shared import SYS_MESSAGE_TYPE
from battle_royale_progression_common.battle_royale_progression_constants import SM_TYPES

def registerSystemMessagesTypes():
    SYS_MESSAGE_TYPE.inject(SM_TYPES)
    return


def initProgression():
    registerSystemMessagesTypes()
    from battle_royale.gui.game_control import registerBRProgressionAwardControllers
    registerBRProgressionAwardControllers()
    from battle_royale.notification import registerClientNotificationHandlers
    registerClientNotificationHandlers()
    from battle_royale.messenger.formatters import registerMessengerServerFormatters
    registerMessengerServerFormatters()
    return
