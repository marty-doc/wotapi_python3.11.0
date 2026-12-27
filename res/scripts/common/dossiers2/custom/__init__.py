# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/dossiers2/custom/__init__.py
from __future__ import absolute_import

def init():
    from dossiers2.custom.cache import buildCache
    buildCache()
    from dossiers2.custom.collector20 import loadCollector20Config
    loadCollector20Config()
    from dossiers2.custom.dependencies import init as dependencies_init
    dependencies_init()
    return
