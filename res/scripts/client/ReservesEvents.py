# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/ReservesEvents.py
from __future__ import absolute_import
import Event

class ReservesEvents(object):

    def __init__(self):
        self.onShowPanel = Event.Event()
        self.onSelectedReserve = Event.Event()
        self.onUpdate = Event.Event()
        self.onShownPanel = Event.Event()
        self.hidePanel = Event.Event()
        self.showPanel = Event.Event()
        self.onChangedReservesModifier = Event.Event()
        return


randomReservesEvents = ReservesEvents()
