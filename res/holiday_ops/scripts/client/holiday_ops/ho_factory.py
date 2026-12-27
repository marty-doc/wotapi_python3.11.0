# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/ho_factory.py
from __future__ import absolute_import
from holiday_ops.gui.game_control.ho_controller import HolidayOpsController
from holiday_ops.processor import CommandsProcessor
from holiday_ops.requester import HORequester
from holiday_ops_common.ho_constants import CurrentHOConstants
from skeletons.festivity_factory import IFestivityFactory

class HolidayOpsFactory(IFestivityFactory):

    def __init__(self):
        self.__requester = HORequester()
        self.__processor = CommandsProcessor()
        self.__controller = HolidayOpsController()
        self.__dataSyncKey = CurrentHOConstants.PDATA_KEY
        return

    def getDataSyncKey(self):
        return self.__dataSyncKey

    def getRequester(self):
        return self.__requester

    def getProcessor(self):
        return self.__processor

    def getController(self):
        return self.__controller
