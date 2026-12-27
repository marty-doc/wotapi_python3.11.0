# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/container_views/example_view_skeleton/context.py
from gui.impl.lobby.container_views.base.context import TankmanContext

class ExampleViewContext(TankmanContext):
    __slots__ = ('_exampleField', )

    def __init__(self, tankmanID):
        self._exampleField = None
        super(ExampleViewContext, self).__init__(tankmanID)
        return

    @property
    def exampleField(self):
        return self._exampleField

    def update(self, tankmanID):
        super(ExampleViewContext, self).update(tankmanID)
        self._exampleField = self._getExampleField()
        return

    def _getExampleField(self):
        return 'some value'
