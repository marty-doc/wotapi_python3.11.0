# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/events_debugger.py
from __future__ import absolute_import
from debug_utils import LOG_DEBUG_DEV

def _iterEventNames(events):
    return (name for name in dir(events) if name.startswith('on'))


class EventsDebugger(object):

    def __init__(self, events):
        for eventName in self._iterEventNames(events):
            event = getattr(events, eventName)
            processor = getattr(self, eventName)
            event += processor

        return

    def _getDebugPrefix(self):
        return '[EVENT]'

    def _buildDebugString(self, item):
        return '%s %s' % (self._getDebugPrefix(), item)

    def _iterEventNames(self, events):
        return (eventName for eventName in _iterEventNames(events) if self._shouldHandle(eventName))

    def _shouldHandle(self, eventName):
        return True

    def __getattr__(self, item):
        return (lambda *args, **kwargs: LOG_DEBUG_DEV(self._buildDebugString(item), *args, **kwargs))
