# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/visual_script/general.py
from __future__ import absolute_import
from uuid_utils import genUUID
from visual_script.block import Block, makeResEditorData, InitParam
from visual_script.slot_types import SLOT_TYPE

class ResourceSelector(Block):

    def __init__(self, *args, **kwargs):
        super(ResourceSelector, self).__init__(*args, **kwargs)
        root, ext = self._getInitParams()
        self._res = self._makeDataInputSlot('res', SLOT_TYPE.RESOURCE)
        self._res.setEditorData(makeResEditorData(root, ext))
        self._out = self._makeDataOutputSlot('out', SLOT_TYPE.RESOURCE, self._exec)
        return

    def _exec(self):
        self._out.setValue(self._res.getValue())
        return

    @classmethod
    def initParams(cls):
        return [InitParam('root', SLOT_TYPE.STR, 'wot'), InitParam('ext', SLOT_TYPE.STR, 'xml')]


class GenerateUniqueString(Block):

    def __init__(self, *args, **kwargs):
        super(GenerateUniqueString, self).__init__(*args, **kwargs)
        self._prefix = self._makeDataInputSlot('prefix', SLOT_TYPE.STR)
        self._res = self._makeDataOutputSlot('res', SLOT_TYPE.STR, self._getData)
        return

    @classmethod
    def blockIcon(cls):
        return ':vse/blocks/text'

    @classmethod
    def blockCategory(cls):
        return 'Strings'

    def _getData(self):
        prefix = self._prefix.getValue() if self._prefix.hasValue() else ''
        self._res.setValue(('{prefix}_{ts}').format(prefix=prefix, ts=genUUID().time))
        return
