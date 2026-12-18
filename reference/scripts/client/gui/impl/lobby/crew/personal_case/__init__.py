# Embedded file name: scripts/client/gui/impl/lobby/crew/personal_case/__init__.py


class IPersonalTab(object):

    def onChangeTankman(self, tankmanID):
        raise NotImplementedError

    def onStopAnimations(self):
        raise NotImplementedError