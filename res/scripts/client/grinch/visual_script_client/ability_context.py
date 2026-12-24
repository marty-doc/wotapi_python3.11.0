# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/visual_script_client/ability_context.py
from __future__ import absolute_import
from visual_script import ASPECT
from visual_script.context import vse_get_property
from visual_script.slot_types import SLOT_TYPE
from visual_script_client import AbilityContextClient

class StackableAbilityContextClient(AbilityContextClient):

    def __init__(self, *args, **kwargs):
        super(StackableAbilityContextClient, self).__init__(*args, **kwargs)
        self.stacks = 0
        return

    def updateStacks(self, stacks):
        self.stacks = stacks
        return

    @vse_get_property(SLOT_TYPE.INT, display_name='GetAbilityStacks', description='returns available ability stacks', aspects=[
     ASPECT.CLIENT])
    def getAbilityStacks(self):
        return int(self.stacks)
