# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch_progression/scripts/common/grinch_progression_common/__init__.py
from __future__ import absolute_import
import typing
if typing.TYPE_CHECKING:
    from typing import Dict, List

def getAvailableForClaimingSteps(activeChaptersConfig, progression, tokensCount):
    chaptersOrder = activeChaptersConfig.values()
    chaptersOrder.sort(key=(lambda item: item['chapterStart']))
    result = {}
    for chapter in chaptersOrder:
        chapterID = chapter['id']
        dataInt = progression.get(chapterID, 0)
        for i, step in enumerate(chapter['steps']):
            if not 1 << i + 1 & dataInt:
                tokensCount -= step['price']
                if tokensCount < 0:
                    return result
                result.setdefault(chapterID, []).append(i + 1)

    return result


def isProgressionCompleted(activeChaptersConf, progression):
    for chapterID, chapter in activeChaptersConf.items():
        chapterPData = progression.get(chapterID, 0)
        for i in range(1, len(chapter['steps']) + 1):
            if 1 << i & chapterPData == 0:
                return False

    return True
