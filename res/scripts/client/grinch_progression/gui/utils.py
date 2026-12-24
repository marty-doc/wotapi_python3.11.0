# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch_progression/scripts/client/grinch_progression/gui/utils.py
from __future__ import absolute_import
from gui.impl import backport
from gui.impl.gen import R
GRINCH_TOKEN_STYLES = ('grinch', 'ny_gp')
GRINCH_TOKEN_STYLE_BY_ID = {'grinch:token': 'grinch'}
GRINCH_PROGRESSION_QUEST_PREFIX = 'grinch:progression:'

def getGrinchTokenImage(size, iconName):
    resource = R.images.grinch_progression.gui.maps.icons.quests.tokens.dyn(size).dyn(iconName)
    if resource.isValid():
        return resource()
    else:
        return


def getGrinchTokenName(iconName):
    return backport.text(R.strings.grinch_progression.tokenTooltip.name.dyn(iconName)())


def getGrinchTokenDescription(iconName):
    return backport.text(R.strings.grinch_progression.tokenTooltip.description.dyn(iconName)())
