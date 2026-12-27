# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/web/web_client_api/ui/strongholds.py
from __future__ import absolute_import
from gui.clans.clan_helpers import getStrongholdUrl
from gui.impl.lobby.clan_supply.clan_supply_helpers import showClanSupplyView
from gui.shared import event_dispatcher as shared_events
from uilogging.clan_supply.constants import ClanSupplyLogKeys
from web.web_client_api import w2c, W2CSchema

class StrongholdsWebApiMixin(object):

    @w2c(W2CSchema, 'strongholds')
    def openStrongholds(self, cmd):
        url = getStrongholdUrl() + cmd.custom_parameters.get('url', '')
        shared_events.showStrongholds(url)
        return

    @w2c(W2CSchema, 'clan_supply')
    def openClanSupply(self, cmd):
        tabID = cmd.custom_parameters.get('page')
        showClanSupplyView(tabId=tabID, parentScreenLog=ClanSupplyLogKeys.CLAN_LANDING)
        return
