# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/helpers/ho_navigation_helper.py
from __future__ import absolute_import
from adisp import adisp_process, isAsync
from gui.shared import g_eventBus, EVENT_BUS_SCOPE
from gui.shared.events import LobbySimpleEvent
from helpers import dependency
from holiday_ops.gui.shared.event_dispatcher import showHolidayOpsMainView
from holiday_ops.gui.shared.events import HolidayOpsEvent
from holiday_ops.helpers.navigation import HolidayOpsNavigation
from skeletons.gui.shared.utils import IHangarSpace

def switchHolidayOpsView(objectName, executeBeforeSwitch=None, **kwargs):
    ctx = {'objectName': objectName, 
       'executeBeforeSwitch': executeBeforeSwitch, 
       'kwargs': kwargs}
    g_eventBus.handleEvent(LobbySimpleEvent(HolidayOpsEvent.SWITCH_HOLIDAY_OPS_VIEW, ctx), EVENT_BUS_SCOPE.LOBBY)
    return


class HolidayOpsNavigationHelper(object):
    hangarSpace = dependency.descriptor(IHangarSpace)

    def onLobbyInited(self):
        g_eventBus.addListener(HolidayOpsEvent.SWITCH_HOLIDAY_OPS_VIEW, self.__onSwitchEvent, EVENT_BUS_SCOPE.LOBBY)
        return

    def clear(self):
        g_eventBus.removeListener(HolidayOpsEvent.SWITCH_HOLIDAY_OPS_VIEW, self.__onSwitchEvent, EVENT_BUS_SCOPE.LOBBY)
        HolidayOpsNavigation.clear()
        return

    @staticmethod
    @adisp_process
    def __onSwitchEvent(event):
        ctx = event.ctx
        objectName = ctx.get('objectName')
        executeBeforeSwitch = ctx.get('executeBeforeSwitch')
        kwargs = ctx.get('kwargs', {})
        if objectName:
            if executeBeforeSwitch:
                if isAsync(executeBeforeSwitch):
                    execRes = yield executeBeforeSwitch()
                else:
                    execRes = executeBeforeSwitch()
                if not execRes:
                    return
            showHolidayOpsMainView(objectName=objectName, **kwargs)
        return
