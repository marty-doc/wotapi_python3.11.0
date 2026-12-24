# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/pet_promo_info_model.py
from frameworks.wulf import ViewModel

class PetPromoInfoModel(ViewModel):
    __slots__ = ('onChallengeSelect', 'onPurchaseSelect')
    PATH = 'coui://holiday_ops/gui/gameface/_dist/production/mono/plugins/holiday_ops/pet_promo_info/pet_promo_info.js'

    def __init__(self, properties=0, commands=2):
        super(PetPromoInfoModel, self).__init__(properties=properties, commands=commands)
        return

    def _initialize(self):
        super(PetPromoInfoModel, self)._initialize()
        self.onChallengeSelect = self._addCommand('onChallengeSelect')
        self.onPurchaseSelect = self._addCommand('onPurchaseSelect')
        return
