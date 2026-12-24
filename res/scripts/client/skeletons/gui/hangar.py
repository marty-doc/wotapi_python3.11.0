# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/gui/hangar.py
from __future__ import absolute_import
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from gui.prb_control.items import FunctionalState

class ICarouselEventEntry(object):

    @staticmethod
    def getIsActive(state):
        raise NotImplementedError
        return
