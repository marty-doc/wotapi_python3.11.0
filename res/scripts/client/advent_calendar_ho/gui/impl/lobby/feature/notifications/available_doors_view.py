# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/notifications/available_doors_view.py
from __future__ import absolute_import
from advent_calendar.gui.impl.lobby.feature.notifications.available_doors_view import AvailableDoorsView as BaseAvailableDoorsView
from gui.impl import backport
from gui.impl.gen import R

class AvailableDoorsView(BaseAvailableDoorsView):
    _DESCRIPTION_RESOURCE = 'coui://advent_calendar_ho/gui/gameface/_dist/production/mono/plugins/lobby/advent_calendar_notification_description/advent_calendar_notification_description.js'
    _BACKGROUND_RESOURCE = 'coui://advent_calendar_ho/gui/gameface/_dist/production/mono/plugins/lobby/advent_calendar_notification_background/advent_calendar_notification_background.js'

    @property
    def rewardImagePath(self):
        return backport.image(R.images.advent_calendar_ho.gui.maps.icons.advent_calendar.notifications.reward())
