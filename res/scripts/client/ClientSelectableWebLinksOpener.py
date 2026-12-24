# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/ClientSelectableWebLinksOpener.py
from __future__ import absolute_import
from ClientSelectableObject import ClientSelectableObject
from gui.shared import g_eventBus, events

class ClientSelectableWebLinksOpener(ClientSelectableObject):

    def onMouseClick(self):
        super(ClientSelectableWebLinksOpener, self).onMouseClick()
        if self.url:
            g_eventBus.handleEvent(events.OpenLinkEvent(events.OpenLinkEvent.PARSED, url=self.url))
        return
