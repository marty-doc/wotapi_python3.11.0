# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/crew/tooltips/experience_stepper_tooltip.py
from frameworks.wulf import ViewSettings, ViewModel
from gui.impl.gen import R
from gui.impl.pub import ViewImpl

class ExperienceStepperTooltip(ViewImpl):

    def __init__(self):
        settings = ViewSettings(R.views.lobby.crew.tooltips.ExperienceStepperTooltip(), model=ViewModel())
        super(ExperienceStepperTooltip, self).__init__(settings)
        return

    @property
    def viewModel(self):
        return super(ExperienceStepperTooltip, self).getViewModel()
