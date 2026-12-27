# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/armor/minor_tooltip.py
from __future__ import absolute_import
from frameworks.wulf.view.view import ViewSettings
from gui.impl.gen import R
from frameworks.wulf import ViewModel
from gui.impl.pub import ViewImpl

class MinorTooltip(ViewImpl):

    def __init__(self):
        settings = ViewSettings(R.views.mono.vehicle_hub.tooltips.minor_tooltip(), model=ViewModel())
        super(MinorTooltip, self).__init__(settings)
        return
