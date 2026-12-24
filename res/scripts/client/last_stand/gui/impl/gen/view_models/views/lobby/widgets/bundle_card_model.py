# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/widgets/bundle_card_model.py
from frameworks.wulf import ViewModel

class BundleCardModel(ViewModel):
    __slots__ = ('onClick', )

    def __init__(self, properties=2, commands=1):
        super(BundleCardModel, self).__init__(properties=properties, commands=commands)
        return

    def getId(self):
        return self._getString(0)

    def setId(self, value):
        self._setString(0, value)
        return

    def getDescriptionKey(self):
        return self._getString(1)

    def setDescriptionKey(self, value):
        self._setString(1, value)
        return

    def _initialize(self):
        super(BundleCardModel, self)._initialize()
        self._addStringProperty('id', '')
        self._addStringProperty('descriptionKey', '')
        self.onClick = self._addCommand('onClick')
        return
