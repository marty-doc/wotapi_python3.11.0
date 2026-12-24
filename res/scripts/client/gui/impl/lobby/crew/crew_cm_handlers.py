# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/crew/crew_cm_handlers.py
from gui.impl.lobby.crew.widget.crew_widget_cm_handlers import CrewContextMenuHandler, CREW
from helpers import dependency
from skeletons.gui.shared import IItemsCache
VISIBLE_OPTIONS = (
 CREW.PERSONAL_FILE,
 CREW.DISMISS,
 CREW.QUICK_TRAINING,
 CREW.SEND_TO_BARRACKS)

class CrewTankmanContextMenuHandler(CrewContextMenuHandler):
    itemsCache = dependency.descriptor(IItemsCache)

    def _generateOptions(self, ctx=None):
        options = super(CrewTankmanContextMenuHandler, self)._generateOptions(ctx)
        return [option for option in options if option.get('id') in VISIBLE_OPTIONS]

    def _initFlashValues(self, ctx):
        tankmanID = int(ctx.tankmanID)
        self._slotIdx = int(ctx.slotIdx)
        self._tankmanID = tankmanID
        self._tankman = self.itemsCache.items.getTankman(tankmanID)
        self._vehicle = self.itemsCache.items.getVehicle(self._tankman.vehicleInvID)
        self._previousViewID = None
        return
