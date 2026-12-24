# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/submodels/home.py
from __future__ import absolute_import
from gui.impl.lobby.lootbox_system.base.submodels.home import Home as BaseHome
from holiday_ops.gui.impl.lobby.lootbox_system.decorators import createHOTooltipContentDecorator
from holiday_ops.gui.impl.lobby.lootbox_system.statistics import Statistics

class Home(BaseHome):

    def __init__(self, viewModel, parentView):
        super(Home, self).__init__(viewModel, parentView)
        self._stats = Statistics()
        return

    @createHOTooltipContentDecorator()
    def createToolTipContent(self, event, contentID):
        return super(Home, self).createToolTipContent(event, contentID)
