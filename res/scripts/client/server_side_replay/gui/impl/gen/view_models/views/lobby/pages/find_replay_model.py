# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: server_side_replay/scripts/client/server_side_replay/gui/impl/gen/view_models/views/lobby/pages/find_replay_model.py
from server_side_replay.gui.impl.gen.view_models.views.lobby.table_base_model import TableBaseModel

class FindReplayModel(TableBaseModel):
    __slots__ = ('onFind', )

    def __init__(self, properties=7, commands=5):
        super(FindReplayModel, self).__init__(properties=properties, commands=commands)
        return

    def _initialize(self):
        super(FindReplayModel, self)._initialize()
        self.onFind = self._addCommand('onFind')
        return
