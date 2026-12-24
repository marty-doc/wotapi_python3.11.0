# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/crew/tooltips/dismissed_toggle_tooltip.py
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from gui.impl.gen.view_models.views.lobby.crew.tooltips.dismissed_toggle_tooltip_model import DismissedToggleTooltipModel
from gui.impl.lobby.crew.crew_helpers.model_setters import setTankmanRestoreInfo
from gui.impl.pub import ViewImpl

class DismissedToggleTooltip(ViewImpl):
    __slots__ = ()

    def __init__(self, *args, **kwargs):
        settings = ViewSettings(R.views.lobby.crew.tooltips.DismissedToggleTooltip(), args=args, kwargs=kwargs)
        settings.model = DismissedToggleTooltipModel()
        super(DismissedToggleTooltip, self).__init__(settings)
        return

    @property
    def viewModel(self):
        return super(DismissedToggleTooltip, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(DismissedToggleTooltip, self)._onLoading(*args, **kwargs)
        self._fillModel()
        return

    def _fillModel(self):
        with self.viewModel.transaction() as vm:
            setTankmanRestoreInfo(vm)
        return
