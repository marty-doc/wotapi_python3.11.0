# Embedded file name: scripts/client/gui/training_room_external_handlers.py
from __future__ import absolute_import
from gui.prb_control.events_dispatcher import g_eventDispatcher
from gui.prb_control.entities.random.pre_queue.vehicles_watcher import RegularVehiclesWatcher
from gui.shared.system_factory import collectTrainingRoomExternalHandlers

class TrainingRoomBaseHandler(object):

    def getArenaFilter(self):
        return None

    def getArenaData(self):
        return None

    def getAdditionalInfo(self):
        return None

    def getIcon(self):
        return None

    def getMaxPlayersInTeam(self):
        return None

    def getObserverValidator(self):
        return None

    def playerReadyHandler(self, result):
        if result:
            g_eventDispatcher.loadTrainingRoom()
        else:
            g_eventDispatcher.loadHangar()

    def getPrebattleLimits(self):
        return None

    def getPrebattlePropertyChecker(self):
        return None

    def getVehicleWatcherType(self):
        return RegularVehiclesWatcher

    def getClientMessageData(self, errorType = None):
        return None

    def isEnabledForGuiTypeName(self, guiTypeName = None):
        return False


def getTrainingRoomHandler(guiType = None):
    handler = collectTrainingRoomExternalHandlers().get(guiType)
    if handler is not None:
        return handler()
    else:
        return TrainingRoomBaseHandler()


def getAllTrainingRoomHandlers():
    handlers = collectTrainingRoomExternalHandlers()
    return [ handler() for handler in handlers.values() ]