# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/common/ui_logger_model.py
from frameworks.wulf import ViewModel

class UiLoggerModel(ViewModel):
    __slots__ = ('log', )

    def __init__(self, properties=0, commands=1):
        super(UiLoggerModel, self).__init__(properties=properties, commands=commands)
        return

    def _initialize(self):
        super(UiLoggerModel, self)._initialize()
        self.log = self._addCommand('log')
        return
