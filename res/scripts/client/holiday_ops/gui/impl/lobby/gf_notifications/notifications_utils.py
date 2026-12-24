# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/notifications_utils.py
from __future__ import absolute_import
from gui.Scaleform.lobby_entry import getLobbyStateMachine
from gui.impl.lobby.hangar.states import HangarState
from gui.prb_control.settings import FUNCTIONAL_FLAG
from gui.shared.event_dispatcher import showStylePreview, hideVehiclePreview, showHangar
from holiday_ops.gui.impl.lobby.states import HolidayOpsState
from holiday_ops.helpers.ho_navigation_helper import switchHolidayOpsView
from holiday_ops.preview import getVehicleCDForPreview

def createNavigationAction(objectName, executeBeforeSwitch=None):

    def switchTo():
        switchHolidayOpsView(objectName, instantly=True, executeBeforeSwitch=executeBeforeSwitch)
        return

    return switchTo


def createStylePreviewAction(style):

    def showPreview():
        hideVehiclePreview(back=False)
        showStylePreview(getVehicleCDForPreview(style), style, descr=style.getDescription(), backCallback=showHangar)
        return

    return showPreview


def isAcceptableState(prbEntity):
    lsm = getLobbyStateMachine()
    inHangar = lsm.getStateByCls(HangarState).isEntered()
    inHolidayOps = lsm.getStateByCls(HolidayOpsState).isEntered()
    isRandomPrbActive = bool(prbEntity.getModeFlags() & FUNCTIONAL_FLAG.RANDOM)
    return (inHangar or inHolidayOps) and isRandomPrbActive
