# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/prb_control/entities/event/pre_queue/scheduler.py
from gui.prb_control.entities.base.scheduler import BaseScheduler
from gui.prb_control.events_dispatcher import g_eventDispatcher
from gui.periodic_battles.models import PrimeTimeStatus
from helpers import dependency
from skeletons.gui.game_control import IEventBattlesController

class EventScheduler(BaseScheduler):
    __eventBattlesCtrl = dependency.descriptor(IEventBattlesController)

    def __init__(self, entity):
        super(EventScheduler, self).__init__(entity)
        self.__isPrimeTime = False
        self.__isConfigured = False
        return

    def init(self):
        status, _, _ = self.__eventBattlesCtrl.getPrimeTimeStatus()
        self.__isPrimeTime = status == PrimeTimeStatus.AVAILABLE
        self.__isConfigured = status != PrimeTimeStatus.NOT_SET
        self.__eventBattlesCtrl.onPrimeTimeStatusUpdated += self.__update
        self.__show(status, isInit=True)
        return

    def fini(self):
        self.__eventBattlesCtrl.onPrimeTimeStatusUpdated -= self.__update
        return

    def __update(self, status):
        isPrimeTime = status == PrimeTimeStatus.AVAILABLE
        isConfigured = status != PrimeTimeStatus.NOT_SET
        if isPrimeTime != self.__isPrimeTime or isConfigured != self.__isConfigured:
            self.__isPrimeTime = isPrimeTime
            self.__isConfigured = isConfigured
            self.__show(status)
            g_eventDispatcher.updateUI()
        return

    def __show(self, status, isInit=False):
        return
