# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/messenger/proto/migration/proxy.py


class MigrationProxy(object):
    __slots__ = ('_proto', )

    def __init__(self, proto):
        super(MigrationProxy, self).__init__()
        self._proto = proto
        return

    def clear(self):
        self._proto = None
        return
