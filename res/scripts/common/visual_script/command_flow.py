# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/visual_script/command_flow.py
from __future__ import absolute_import
from visual_script import ASPECT
from visual_script.block import Block, Meta
from visual_script.slot_types import SLOT_TYPE

class _CommandFlowMeta(Meta):

    @classmethod
    def blockCategory(cls):
        return 'Command Flow'

    @classmethod
    def blockColor(cls):
        return 4367861

    @classmethod
    def blockIcon(cls):
        return ':vse/blocks/cycle'

    @classmethod
    def blockAspects(cls):
        return ASPECT.ALL


class MutexGate(Block, _CommandFlowMeta):

    def __init__(self, *args, **kwargs):
        super(MutexGate, self).__init__(*args, **kwargs)
        self._input = self._makeEventInputSlot('in', self.tryActivate)
        self._lockSlot = self._makeEventInputSlot('lock', self.lock)
        self._releaseSlot = self._makeEventInputSlot('release', self.release)
        self._lockedAtStart = self._makeDataInputSlot('lockedAtStart', SLOT_TYPE.BOOL)
        self._outSlot = self._makeEventOutputSlot('out')
        self._isLocked = False
        self._isReady = False
        return

    def onStartScript(self):
        self._isLocked = self._lockedAtStart.getValue()
        return

    def lock(self):
        self._isLocked = False
        return

    def tryActivate(self):
        if self._isLocked:
            self._outSlot.call()
        else:
            self._isReady = True
        return

    def release(self):
        if self._isReady:
            self._outSlot.call()
        self._isReady = False
        return
