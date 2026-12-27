# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/base_flags.py
from __future__ import absolute_import
import typing
from typing import Dict, List, Optional, Union
if typing.TYPE_CHECKING:
    from gui.shared.gui_items.Vehicle import Vehicle

class IQuestsFlag(object):

    @classmethod
    def isFlagSuitable(cls, questType):
        raise NotImplementedError
        return

    @classmethod
    def formatQuests(cls, vehicle, params):
        raise NotImplementedError
        return

    @classmethod
    def showQuestsInfo(cls, questType, questID):
        raise NotImplementedError
        return
