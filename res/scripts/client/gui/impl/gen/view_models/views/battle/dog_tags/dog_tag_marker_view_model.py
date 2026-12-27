# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/battle/dog_tags/dog_tag_marker_view_model.py
from gui.impl.gen.view_models.views.lobby.dog_tags.dt_dog_tag import DtDogTag

class DogTagMarkerViewModel(DtDogTag):
    __slots__ = ()

    def __init__(self, properties=5, commands=0):
        super(DogTagMarkerViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getAnimation(self):
        return self._getString(4)

    def setAnimation(self, value):
        self._setString(4, value)
        return

    def _initialize(self):
        super(DogTagMarkerViewModel, self)._initialize()
        self._addStringProperty('animation', '')
        return
