# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/ui_kit/image_str_model.py
from frameworks.wulf import ViewModel

class ImageStrModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(ImageStrModel, self).__init__(properties=properties, commands=commands)
        return

    def getImgSource(self):
        return self._getString(0)

    def setImgSource(self, value):
        self._setString(0, value)
        return

    def _initialize(self):
        super(ImageStrModel, self)._initialize()
        self._addStringProperty('imgSource', '')
        return
