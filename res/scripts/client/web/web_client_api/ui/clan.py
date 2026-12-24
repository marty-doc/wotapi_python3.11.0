# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/web/web_client_api/ui/clan.py
from __future__ import absolute_import
from past.builtins import basestring, long
from gui.Scaleform.daapi.settings.views import VIEW_ALIAS
from gui.shared.event_dispatcher import showClanProfileWindow, showClanInvitesWindow, showClanSearchWindow, showClanPersonalInvitesWindow, showBrowserOverlayView
from web.web_client_api import w2c, W2CSchema, Field

class _OpenBrowserOverlaySchema(W2CSchema):
    url = Field(required=True, type=basestring)


class _OpenClanCardSchema(W2CSchema):
    clan_dbid = Field(required=True, type=(int, long))
    clan_abbrev = Field(required=True, type=basestring)


class ClanWindowWebApiMixin(object):

    @w2c(_OpenClanCardSchema, 'clan_card_window')
    def clanCardWindow(self, cmd):
        showClanProfileWindow(cmd.clan_dbid, cmd.clan_abbrev)
        return

    @w2c(W2CSchema, 'clan_invites_window')
    def handleOpenClanInvites(self, cmd):
        showClanInvitesWindow()
        return

    @w2c(W2CSchema, 'clan_search_window')
    def handleOpenClanSearch(self, cmd):
        showClanSearchWindow()
        return

    @w2c(W2CSchema, 'clan_personal_invites_window')
    def handleOpenPersonalInvites(self, cmd):
        showClanPersonalInvitesWindow()
        return

    @w2c(_OpenBrowserOverlaySchema, name='clan_ads_overlay')
    def handleOpenClanAds(self, cmd):
        showBrowserOverlayView(cmd.url, alias=VIEW_ALIAS.STRONGHOLD_ADS)
        return
