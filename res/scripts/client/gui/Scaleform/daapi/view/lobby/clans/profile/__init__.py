# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/__init__.py
from __future__ import absolute_import
from gui.shared.utils.functions import getArenaGeometryName
from gui.impl import backport
from gui.impl.gen import R
MAX_MEMBERS_IN_CLAN = 100

def getI18ArenaById(arenaId):
    mapName = getArenaGeometryName(arenaId)
    dynAccessor = R.strings.arenas.dyn(('c_{}').format(mapName))
    if dynAccessor.isValid():
        return backport.text(dynAccessor.name())
    return mapName
