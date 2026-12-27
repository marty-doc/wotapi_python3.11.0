# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/gui/impl/gen/view_models/views/lobby/mission_progress_level_model.py
from story_mode.gui.impl.gen.view_models.views.lobby.progress_level_model import ProgressLevelModel

class MissionProgressLevelModel(ProgressLevelModel):
    __slots__ = ()

    def __init__(self, properties=5, commands=0):
        super(MissionProgressLevelModel, self).__init__(properties=properties, commands=commands)
        return

    def getTotal(self):
        return self._getNumber(4)

    def setTotal(self, value):
        self._setNumber(4, value)
        return

    def _initialize(self):
        super(MissionProgressLevelModel, self)._initialize()
        self._addNumberProperty('total', 0)
        return
