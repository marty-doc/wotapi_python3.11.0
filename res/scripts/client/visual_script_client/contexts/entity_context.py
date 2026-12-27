# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/visual_script_client/contexts/entity_context.py
from __future__ import absolute_import
import weakref
from visual_script.context import VScriptContext, vse_get_property
from visual_script.misc import ASPECT
from visual_script.slot_types import SLOT_TYPE

class EntityContextClient(VScriptContext):

    def __init__(self, owner):
        super(EntityContextClient, self).__init__(ASPECT.CLIENT)
        self._owner = owner
        return

    def destroy(self):
        super(EntityContextClient, self).destroy()
        self._owner = None
        return

    @vse_get_property(SLOT_TYPE.ENTITY, display_name='Self', description='Return instance of current entity', aspects=[
     ASPECT.CLIENT])
    def getSelf(self):
        return weakref.proxy(self._owner.entity)
