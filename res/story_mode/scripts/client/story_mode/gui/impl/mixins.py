# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/gui/impl/mixins.py
from __future__ import absolute_import
from PlayerEvents import g_playerEvents

class DestroyWindowOnDisconnectMixin(object):
    __slots__ = ()

    def __init__(self, *args, **kwargs):
        super(DestroyWindowOnDisconnectMixin, self).__init__(*args, **kwargs)
        g_playerEvents.onDisconnected += self.__disconnectHandler
        return

    def _finalize(self):
        g_playerEvents.onDisconnected -= self.__disconnectHandler
        super(DestroyWindowOnDisconnectMixin, self)._finalize()
        return

    def __disconnectHandler(self):
        self.destroy()
        return
