# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/events_containers/common/container_wrappers.py
from __future__ import absolute_import
from functools import wraps
from constants import IS_DEVELOPMENT

def activateEventsContainer(withDebug=True, withCGF=True):

    def decorator(method):

        @wraps(method)
        def wrapper(*args, **kwargs):
            eventsContainer = method(*args, **kwargs)
            if IS_DEVELOPMENT and withDebug and kwargs.get('withDebug', True):
                eventsContainer.debugEvents()
            if withCGF:
                eventsContainer.attachCoreEvents()
            return eventsContainer

        return wrapper

    return decorator
