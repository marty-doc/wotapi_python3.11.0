# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/gui/impl/lobby/page/lobby_header.py
from __future__ import absolute_import
from gui.impl.gen import R
from gui.impl.lobby.page.lobby_header import LobbyHeader

class GrinchLobbyHeader(LobbyHeader):

    def _getChildComponents(self):
        header = R.aliases.lobby_header.default
        childComponents = super(GrinchLobbyHeader, self)._getChildComponents()
        childComponents.pop(header.ReservesEntryPoint())
        return childComponents
