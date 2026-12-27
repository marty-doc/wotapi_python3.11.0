# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/gen/view_models/views/battle/enums.py
from enum import Enum

class BanState(Enum):
    PREPICK = 'prepick'
    VOTING = 'voting'
    FINISHED = 'finished'
    NONE = 'none'


class CandidateState(Enum):
    NOSELECTED = 'noSelected'
    DONTBANSELECTED = 'dontBanSelected'
    SINGLECANDIDATE = 'singleCandidate'
    MULTIPLECANDIDATES = 'multipleCandidates'
