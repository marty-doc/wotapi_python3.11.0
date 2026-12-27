# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client_common/hints/battle/manager.py
from __future__ import absolute_import
import typing
from hints_common.battle import manager
from hints.battle.schemas.base import clientHintSchema
if typing.TYPE_CHECKING:
    from hints.battle.schemas.base import CHMType
SCHEMA_TAG = 'clientSchema'

def init():
    manager.init(schemaTag=SCHEMA_TAG, defaultSchema=clientHintSchema)
    return


def get():
    return manager.get()
