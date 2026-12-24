# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/battle_control/controllers/repository.py
from __future__ import absolute_import
from gui.battle_control.controllers.repositories import ClassicControllersRepository
from gui.shared.system_factory import registerDynamicBattleControllerRepo
from holiday_ops.gui.battle_control.controllers.sound_ctrls.holiday_ops_battle_sounds import HolidayOpsSoundController

class HolidayOpsControllerRepository(ClassicControllersRepository):
    __slots__ = ()

    @classmethod
    def create(cls, setup):
        repository = super(HolidayOpsControllerRepository, cls).create(setup)
        repository.addController(HolidayOpsSoundController())
        return repository


def registerHolidayOpsBattleRepo():
    registerDynamicBattleControllerRepo(HolidayOpsControllerRepository)
    return
