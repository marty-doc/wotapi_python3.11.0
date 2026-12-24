# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/common/grinch_common/visual_script_common/cgf_blocks.py
from __future__ import absolute_import
from visual_script import ASPECT
from visual_script.block import Block
from visual_script.cgf_blocks import CGFMeta
from visual_script.dependency import dependencyImporter
from visual_script.slot_types import SLOT_TYPE
CGF, GenericComponents = dependencyImporter('CGF', 'GenericComponents')

class GrinchAttachPosition(Block, CGFMeta):

    def __init__(self, *args, **kwargs):
        super(GrinchAttachPosition, self).__init__(*args, **kwargs)
        self._in = self._makeEventInputSlot('in', self._execute)
        self._go = self._makeDataInputSlot('go', SLOT_TYPE.GAME_OBJECT)
        self._target = self._makeDataInputSlot('target', SLOT_TYPE.GAME_OBJECT)
        self._out = self._makeEventOutputSlot('out')
        return

    def _execute(self):
        go = self._go.getValue()
        target = self._target.getValue()
        queue = CGF.CommandQueue(go.spaceID)
        queue.createComponent(go, GenericComponents.PositionConstraintComponent, target.uuid)
        self._out.call()
        return

    @classmethod
    def blockCategory(cls):
        return 'Grinch'

    @classmethod
    def blockAspects(cls):
        return [ASPECT.SERVER, ASPECT.CLIENT]
