# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/impl/lobby/crew/ls_crew_presenter.py
from __future__ import absolute_import
from CurrentVehicle import g_currentVehicle
from gui.shared.gui_items import checkForTags
from gui.impl.lobby.hangar.presenters.crew_presenter import CrewPresenter
from items.tankmen import MAX_SKILL_LEVEL

class LSCrewPresenter(CrewPresenter):

    def _createTankmanModel(self, tman, battleBoosterBonus, isQuickTrainingEnabled, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses):
        model = super(LSCrewPresenter, self)._createTankmanModel(tman, battleBoosterBonus, isQuickTrainingEnabled, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)
        if g_currentVehicle.isPresent() and checkForTags(g_currentVehicle.item.tags, 'lockCrewSkills'):
            model.setNewPerksCount(0)
            model.setNewBonusPerksCount(0)
            model.setTrainingProgress(MAX_SKILL_LEVEL)
        return model
