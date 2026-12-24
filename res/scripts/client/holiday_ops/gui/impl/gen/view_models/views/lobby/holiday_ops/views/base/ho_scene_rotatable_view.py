# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/base/ho_scene_rotatable_view.py
from frameworks.wulf import ViewModel

class HoSceneRotatableView(ViewModel):
    __slots__ = ('onMouseOver3dScene', 'onMoveSpace')

    def __init__(self, properties=1, commands=2):
        super(HoSceneRotatableView, self).__init__(properties=properties, commands=commands)
        return

    def getIsMoveSpaceEnable(self):
        return self._getBool(0)

    def setIsMoveSpaceEnable(self, value):
        self._setBool(0, value)
        return

    def _initialize(self):
        super(HoSceneRotatableView, self)._initialize()
        self._addBoolProperty('isMoveSpaceEnable', True)
        self.onMouseOver3dScene = self._addCommand('onMouseOver3dScene')
        self.onMoveSpace = self._addCommand('onMoveSpace')
        return
