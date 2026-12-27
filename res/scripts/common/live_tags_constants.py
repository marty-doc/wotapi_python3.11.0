# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/live_tags_constants.py
from __future__ import absolute_import

class LIVE_TAG_TYPES:
    TOP_DAMAGE = 0
    TOP_BLOCK = 1
    TOP_ASSIST = 2
    ALL = (
     TOP_DAMAGE, TOP_BLOCK, TOP_ASSIST)
    NAMES = ('damage', 'block', 'assist')
