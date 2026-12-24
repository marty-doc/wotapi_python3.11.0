# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/battle/classic/map_info_tip.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.meta.MapInfoTipMeta import MapInfoTipMeta
from helpers import dependency
from skeletons.gui.battle_session import IBattleSessionProvider

class MapInfoTip(MapInfoTipMeta):
    __sessionProvider = dependency.descriptor(IBattleSessionProvider)

    def _populate(self):
        super(MapInfoTip, self)._populate()
        self.as_setEnabledS(self.__sessionProvider.arenaVisitor.extra.isMapsInDevelopmentEnabled())
        return
