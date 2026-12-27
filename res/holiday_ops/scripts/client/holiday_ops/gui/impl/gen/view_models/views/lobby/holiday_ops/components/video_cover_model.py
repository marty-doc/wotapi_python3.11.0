# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/video_cover_model.py
from frameworks.wulf import ViewModel

class VideoCoverModel(ViewModel):
    __slots__ = ('onClick', )

    def __init__(self, properties=0, commands=1):
        super(VideoCoverModel, self).__init__(properties=properties, commands=commands)
        return

    def _initialize(self):
        super(VideoCoverModel, self)._initialize()
        self.onClick = self._addCommand('onClick')
        return
