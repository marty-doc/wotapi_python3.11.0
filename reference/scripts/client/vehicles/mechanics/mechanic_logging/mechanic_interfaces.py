# Embedded file name: scripts/client/vehicles/mechanics/mechanic_logging/mechanic_interfaces.py


class IMechanicInputLoggingComponent(object):

    def getMechanicLogState(self):
        raise NotImplementedError