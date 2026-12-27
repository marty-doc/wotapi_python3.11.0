# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/maps_training/maps_training_queue_model.py
from frameworks.wulf import ViewModel
from gui.impl.gen import R

class MapsTrainingQueueModel(ViewModel):
    __slots__ = ('onQuit', 'onMenu', 'onShowPrevTip', 'onShowNextTip', 'onMoveSpace',
                 'onMouseOver3dScene')
    DELAY_DEFAULT = ''
    DELAY_NORMAL = 'normal'
    DELAY_LONG = 'long'

    def __init__(self, properties=4, commands=6):
        super(MapsTrainingQueueModel, self).__init__(properties=properties, commands=commands)
        return

    def getTime(self):
        return self._getString(0)

    def setTime(self, value):
        self._setString(0, value)
        return

    def getDescrTip(self):
        return self._getResource(1)

    def setDescrTip(self, value):
        self._setResource(1, value)
        return

    def getIsDelay(self):
        return self._getBool(2)

    def setIsDelay(self, value):
        self._setBool(2, value)
        return

    def getDelayStatus(self):
        return self._getString(3)

    def setDelayStatus(self, value):
        self._setString(3, value)
        return

    def _initialize(self):
        super(MapsTrainingQueueModel, self)._initialize()
        self._addStringProperty('time', '')
        self._addResourceProperty('descrTip', R.invalid())
        self._addBoolProperty('isDelay', False)
        self._addStringProperty('delayStatus', '')
        self.onQuit = self._addCommand('onQuit')
        self.onMenu = self._addCommand('onMenu')
        self.onShowPrevTip = self._addCommand('onShowPrevTip')
        self.onShowNextTip = self._addCommand('onShowNextTip')
        self.onMoveSpace = self._addCommand('onMoveSpace')
        self.onMouseOver3dScene = self._addCommand('onMouseOver3dScene')
        return
