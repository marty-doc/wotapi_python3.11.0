# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/persistent_data_cache_common/serializers.py
from __future__ import absolute_import
import typing, wg_pickle
if typing.TYPE_CHECKING:
    from persistent_data_cache_common.types import TData

class ISerializer(object):
    __slots__ = ()

    def deserialize(self, serializedData):
        raise NotImplementedError
        return

    def serialize(self, rawData):
        raise NotImplementedError
        return

    def rollbackSideEffects(self):
        raise NotImplementedError
        return


class WGPickleSerializer(ISerializer):
    __slots__ = ()

    def deserialize(self, serializedData):
        return wg_pickle.loads(serializedData)

    def serialize(self, rawData):
        return wg_pickle.dumps(rawData)

    def rollbackSideEffects(self):
        return


defaultSerializer = WGPickleSerializer()
