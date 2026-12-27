# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/impl/lobby/tooltips/additional_data_tooltip.py
from __future__ import absolute_import
from frameworks.wulf import ViewSettings, ViewModel
from gui.impl.gen import R
from gui.impl.pub import ViewImpl

class AdditionalDataTooltipView(ViewImpl):

    def __init__(self):
        super(AdditionalDataTooltipView, self).__init__(ViewSettings(R.views.last_stand.mono.lobby.tooltips.additional_data_tooltip(), model=ViewModel()))
        return
