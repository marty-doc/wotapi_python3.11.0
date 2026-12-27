# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/user_missions/tooltips/pm4_banner_tooltip.py
from __future__ import absolute_import
from frameworks.wulf import ViewModel
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from gui.impl.pub import ViewImpl

class PM4BannerTooltipView(ViewImpl):

    def __init__(self, layoutID=R.views.mono.user_missions.tooltips.pm4_banner_tooltip()):
        settings = ViewSettings(layoutID, model=ViewModel())
        super(PM4BannerTooltipView, self).__init__(settings)
        return
