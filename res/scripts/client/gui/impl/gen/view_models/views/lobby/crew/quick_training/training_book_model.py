# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/crew/quick_training/training_book_model.py
from frameworks.wulf import ViewModel

class TrainingBookModel(ViewModel):
    __slots__ = ()

    def __init__(self, properties=17, commands=0):
        super(TrainingBookModel, self).__init__(properties=properties, commands=commands)
        return

    def getIntCD(self):
        return self._getNumber(0)

    def setIntCD(self, value):
        self._setNumber(0, value)
        return

    def getType(self):
        return self._getString(1)

    def setType(self, value):
        self._setString(1, value)
        return

    def getIcon(self):
        return self._getString(2)

    def setIcon(self, value):
        self._setString(2, value)
        return

    def getTitle(self):
        return self._getString(3)

    def setTitle(self, value):
        self._setString(3, value)
        return

    def getMainText(self):
        return self._getString(4)

    def setMainText(self, value):
        self._setString(4, value)
        return

    def getAdditionalText(self):
        return self._getString(5)

    def setAdditionalText(self, value):
        self._setString(5, value)
        return

    def getBookAddedXp(self):
        return self._getNumber(6)

    def setBookAddedXp(self, value):
        self._setNumber(6, value)
        return

    def getAvailableCount(self):
        return self._getNumber(7)

    def setAvailableCount(self, value):
        self._setNumber(7, value)
        return

    def getSelectedCount(self):
        return self._getNumber(8)

    def setSelectedCount(self, value):
        self._setNumber(8, value)
        return

    def getPostProgressionClaimCount(self):
        return self._getNumber(9)

    def setPostProgressionClaimCount(self, value):
        self._setNumber(9, value)
        return

    def getHasError(self):
        return self._getBool(10)

    def setHasError(self, value):
        self._setBool(10, value)
        return

    def getHasPotentialLoss(self):
        return self._getBool(11)

    def setHasPotentialLoss(self, value):
        self._setBool(11, value)
        return

    def getCanBuyBook(self):
        return self._getBool(12)

    def setCanBuyBook(self, value):
        self._setBool(12, value)
        return

    def getIsDisabled(self):
        return self._getBool(13)

    def setIsDisabled(self, value):
        self._setBool(13, value)
        return

    def getIsPersonal(self):
        return self._getBool(14)

    def setIsPersonal(self, value):
        self._setBool(14, value)
        return

    def getIsPostProgressionShown(self):
        return self._getBool(15)

    def setIsPostProgressionShown(self, value):
        self._setBool(15, value)
        return

    def getCanAddMoreBooks(self):
        return self._getBool(16)

    def setCanAddMoreBooks(self, value):
        self._setBool(16, value)
        return

    def _initialize(self):
        super(TrainingBookModel, self)._initialize()
        self._addNumberProperty('intCD', 0)
        self._addStringProperty('type', '')
        self._addStringProperty('icon', '')
        self._addStringProperty('title', '')
        self._addStringProperty('mainText', '')
        self._addStringProperty('additionalText', '')
        self._addNumberProperty('bookAddedXp', 0)
        self._addNumberProperty('availableCount', 0)
        self._addNumberProperty('selectedCount', 0)
        self._addNumberProperty('postProgressionClaimCount', 0)
        self._addBoolProperty('hasError', False)
        self._addBoolProperty('hasPotentialLoss', False)
        self._addBoolProperty('canBuyBook', False)
        self._addBoolProperty('isDisabled', False)
        self._addBoolProperty('isPersonal', False)
        self._addBoolProperty('isPostProgressionShown', False)
        self._addBoolProperty('canAddMoreBooks', False)
        return
