# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/collection/loggers.py
import logging

def getLogger(loggerName):
    return logging.getLogger(('Collections:{}').format(loggerName))


def getCdnCacheLogger():
    return getLogger('CdnCache')


def getLocalCacheLogger():
    return getLogger('LocalCache')
