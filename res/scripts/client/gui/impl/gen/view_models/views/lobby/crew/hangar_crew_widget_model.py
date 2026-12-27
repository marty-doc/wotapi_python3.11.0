# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/hangar_crew_widget_model.py
from frameworks.wulf import ViewModel

class HangarCrewWidgetModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(HangarCrewWidgetModel, self).__init__(properties=properties, commands=commands)
        return

    def getSyncInitiator(self):
        return self._getNumber(0)

    def setSyncInitiator(self, value):
        self._setNumber(0, value)
        return

    def _initialize(self):
        super(HangarCrewWidgetModel, self)._initialize()
        self._addNumberProperty('syncInitiator', 0)
        return
