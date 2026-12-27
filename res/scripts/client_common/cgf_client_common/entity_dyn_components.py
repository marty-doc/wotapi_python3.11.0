# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client_common/cgf_client_common/entity_dyn_components.py
from __future__ import absolute_import
import BigWorld
from constants import IS_EDITOR

class DynamicScriptComponentStub(object):
    pass


ReplicableDynamicScriptComponent = (IS_EDITOR or BigWorld).DynamicScriptComponent if 1 else DynamicScriptComponentStub
