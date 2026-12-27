# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/impl/lobby/tooltips/skill_order_tooltip.py
from __future__ import absolute_import
from frameworks.wulf import ViewSettings, ViewFlags, ViewModel
from gui.impl.gen import R
from gui.impl.pub import ViewImpl

class SkillOrderTooltip(ViewImpl):

    def __init__(self):
        settings = ViewSettings(R.views.frontline.mono.lobby.tooltips.skill_order_tooltip(), ViewFlags.VIEW, ViewModel())
        super(SkillOrderTooltip, self).__init__(settings)
        return
