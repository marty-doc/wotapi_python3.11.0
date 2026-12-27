# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/quest_flags_getters.py
from __future__ import absolute_import
from comp7.gui.Scaleform.daapi.view.lobby.hangar.header_helpers.flag_constants import QuestFlagTypes
from gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags_getters import BaseQuestFlagsGetter

class Comp7QuestFlagsGetter(BaseQuestFlagsGetter):
    _SUPPORTED_FLAGS = (
     QuestFlagTypes.COMP7, QuestFlagTypes.MARATHON)


class Comp7TournamentQuestFlagsGetter(BaseQuestFlagsGetter):
    _SUPPORTED_FLAGS = (
     QuestFlagTypes.PERSONAL_MISSIONS, QuestFlagTypes.BATTLE, QuestFlagTypes.MARATHON, QuestFlagTypes.ELEN)
