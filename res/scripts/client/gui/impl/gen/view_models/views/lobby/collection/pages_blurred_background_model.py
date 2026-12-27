# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/collection/pages_blurred_background_model.py
from frameworks.wulf import ViewModel

class PagesBlurredBackgroundModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=1, commands=0):
        super(PagesBlurredBackgroundModel, self).__init__(properties=properties, commands=commands)
        return

    def getMain(self):
        return self._getString(0)

    def setMain(self, value):
        self._setString(0, value)
        return

    def _initialize(self):
        super(PagesBlurredBackgroundModel, self)._initialize()
        self._addStringProperty('main', 'img://gui/maps/icons/collections/collections_content/battlePass/battlePass10/bgMain.png')
        return
