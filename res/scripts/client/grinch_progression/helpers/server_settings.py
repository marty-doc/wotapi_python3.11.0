# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch_progression/scripts/client/grinch_progression/helpers/server_settings.py
from __future__ import absolute_import
from collections import namedtuple

class GrinchProgressionConfig(namedtuple('GrinchProgressionConfig', ('progressionTokenID', 'seasons'))):
    __slots__ = ()

    def __new__(cls, **kwargs):
        defaults = dict(progressionTokenID=str, seasons={})
        defaults.update(kwargs)
        return super(GrinchProgressionConfig, cls).__new__(cls, **defaults)

    def asDict(self):
        return self._asdict()

    def replace(self, data):
        allowedFields = self._fields
        dataToUpdate = dict((k, v) for k, v in data.items() if k in allowedFields)
        return self._replace(**dataToUpdate)

    @classmethod
    def defaults(cls):
        return cls()
