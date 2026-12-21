# Embedded file name: scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/veh_skill_tree/presenter_location_controller.py


class IPresenterLocationController(object):

    def _initializeLocation(self):
        raise NotImplementedError

    def _finalizeLocation(self):
        raise NotImplementedError