# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/persistent_data_cache/version.py
from __future__ import absolute_import
import typing, constants
from helpers import version
from persistent_data_cache_common.common import getLogger
_logger = getLogger('Version')

def getClientPDCVersion():
    clientVersion = version.getClientVersion()
    locVersion = version.getLocalizationVersion()
    result = (
     clientVersion.version,
     clientVersion.meta.overrides,
     clientVersion.meta.client,
     clientVersion.meta.realm,
     locVersion.version,
     locVersion.revision,
     locVersion.language)
    if not constants.IS_DEVELOPMENT and '' in result:
        _logger.error('Invalid client version: %s', result)
        return None
    else:
        return result
