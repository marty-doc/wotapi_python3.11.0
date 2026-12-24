# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/shared/events.py
from __future__ import absolute_import
from gui.shared.event_bus import SharedEvent
from gui.shared.events import HasCtxEvent

class HolidayOpsEvent(HasCtxEvent):
    SWITCH_HOLIDAY_OPS_VIEW = 'switchHolidayOpsView'


class SackOwnerEvent(SharedEvent):
    SACK_OWNER_PAGE_VISITED = 'sackOwnerPageVisited'
    TO_HANGAR = 'toHangar'
    START_PURCHASE = 'startPurchase'
    END_PURCHASE = 'endPurchase'


class CelebrityAnimationEvent(HasCtxEvent):
    ANIMATION_VIEW_CLOSED = 'animationViewClosed'
    CLOSE_ANIMATION_VIEW = 'closeAnimationView'


class CelebrityStoriesEvent(HasCtxEvent):
    STORIES_VIEW_CLOSED = 'storiesViewClosed'


class MarketPlaceRewardEvent(HasCtxEvent):
    ON_VEHICLE_APPEARANCE_RESET = 'onVehicleAppearanceReset'


class GladeVisibilityEvent(HasCtxEvent):
    START_FADE_IN = 'startFadeIn'
    END_FADE_IN = 'endFadeIn'
    START_FADE_OUT = 'startFadeOut'
    END_FADE_OUT = 'endFadeOut'
    GLADE_FINALIZE = 'gladeFinalize'


class ResourcesConverterPopup(SharedEvent):
    SHOW = 'ResourcesConverterPopup/show'
    HIDE = 'ResourcesConverterPopup/hide'


class ResourcesEvent(HasCtxEvent):
    RESOURCE_COLLECTED = 'resourceCollected'
    FRIEND_RESOURCE_COLLECTED = 'friendResourceCollected'


class LevelUpAnimation(HasCtxEvent):
    START = 'start'
    END = 'end'
    CHANGED_VIEW = 'changedView'


class InitialNotificationEvent(SharedEvent):
    INITIAL_NOTIFICATION_SHOWN = 'initialNotificationShown'


class ObjectHoverEvent(HasCtxEvent):
    HOVER_IN = 'hoverIn'
    HOVER_OUT = 'hoverOut'
