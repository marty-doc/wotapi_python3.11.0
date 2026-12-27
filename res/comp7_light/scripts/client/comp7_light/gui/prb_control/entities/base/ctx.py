# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_light/scripts/client/comp7_light/gui/prb_control/entities/base/ctx.py
from __future__ import absolute_import
from gui.prb_control.entities.base.ctx import PrbAction
from gui.shared.utils.decorators import ReprInjector

@ReprInjector.withParent(('getSquadSize', 'squadSize'))
class Comp7LightPrbAction(PrbAction):

    def __init__(self, actionName, squadSize, mmData=0, accountsToInvite=None):
        super(Comp7LightPrbAction, self).__init__(actionName, mmData, accountsToInvite)
        self.__squadSize = squadSize
        return

    def getSquadSize(self):
        return self.__squadSize
