# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/lobby/image_view/image_view.py
from __future__ import absolute_import
from gui.impl.lobby.common.sound_constants import HANGAR_FILTERED_SOUND_SPACE
from gui.Scaleform.daapi.view.meta.ImageViewMeta import ImageViewMeta
_IMAGE_ROOT_PATH = '../maps/icons/imageView'

class ImageView(ImageViewMeta):
    _COMMON_SOUND_SPACE = HANGAR_FILTERED_SOUND_SPACE

    def __init__(self, ctx=None):
        super(ImageView, self).__init__(ctx)
        self.__image = ctx['img']
        return

    def _populate(self):
        super(ImageView, self)._populate()
        self.setBgPath()
        return

    def onClose(self):
        self.destroy()
        return

    def setBgPath(self):
        image = ('').join((_IMAGE_ROOT_PATH, '/', self.__image))
        self.flashObject.as_setBgPath(image)
        return
