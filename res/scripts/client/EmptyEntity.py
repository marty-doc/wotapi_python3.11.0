# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/EmptyEntity.py
from __future__ import absolute_import
import BigWorld

class EmptyEntity(BigWorld.Entity):

    def __init__(self):
        super(EmptyEntity, self).__init__()
        self.filter = BigWorld.AvatarFilter()
        return

    def onLeaveWorld(self):
        return
