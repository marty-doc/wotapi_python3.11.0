# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/web/web_client_api/shop/actions.py
from __future__ import absolute_import
from gui.Scaleform.daapi.view.lobby.store.actions_formatters import getAllActionsInfoIterator
from helpers import dependency
from web.web_client_api import w2c, W2CSchema
from skeletons.gui.server_events import IEventsCache
from web.web_client_api.shop import formatters

def _filterActions(act):
    return act.isAvailable().isValid


class ActionsWebApiMixin(object):
    eventsCache = dependency.descriptor(IEventsCache)

    @w2c(W2CSchema, 'get_actions')
    def getActions(self, _):
        actions = self.eventsCache.getActions(filterFunc=_filterActions).values()
        entities = self.eventsCache.getActionEntities()
        actionsInfo = getAllActionsInfoIterator(actions, entities) if actions else []
        fmt = formatters.makeActionFormatter().format
        return [fmt(actionInfo) for actionInfo in actionsInfo]
