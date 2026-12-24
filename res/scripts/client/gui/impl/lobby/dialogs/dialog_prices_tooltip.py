# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/dialogs/dialog_prices_tooltip.py
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from gui.impl.gen.view_models.windows.dialog_prices_tooltip_model import DialogPricesTooltipModel
from gui.impl.pub import ViewImpl

class DialogPricesTooltip(ViewImpl):
    __slots__ = ()

    def __init__(self, *args, **kwargs):
        settings = ViewSettings(R.views.common.dialog_view.components.dialog_prices_tooltip.DialogPricesTooltip())
        settings.model = DialogPricesTooltipModel()
        settings.args = args
        settings.kwargs = kwargs
        super(DialogPricesTooltip, self).__init__(settings)
        return

    @property
    def viewModel(self):
        return super(DialogPricesTooltip, self).getViewModel()

    def setData(self, valueMainCost, iconMainCost, labelMainCost, valueAdditionalCost, iconAdditionalCost, labelAdditionalCost, totalCost, labelTotalCost):
        with self.viewModel.transaction() as model:
            model.setValueMainCost(valueMainCost)
            model.setIconMainCost(iconMainCost)
            model.setLabelMainCost(labelMainCost)
            model.setValueAdditionalCost(valueAdditionalCost)
            model.setIconAdditionalCost(iconAdditionalCost)
            model.setLabelAdditionalCost(labelAdditionalCost)
            model.setTotalCost(self.gui.systemLocale.getNumberFormat(totalCost))
            model.setLabelTotalCost(labelTotalCost)
        return
