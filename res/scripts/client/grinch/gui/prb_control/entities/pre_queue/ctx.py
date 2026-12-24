# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/gui/prb_control/entities/pre_queue/ctx.py
from __future__ import absolute_import
from grinch_common.grinch_constants import QUEUE_TYPE
from gui.prb_control.entities.base.pre_queue.ctx import QueueCtx
from gui.shared.utils.decorators import ReprInjector

@ReprInjector.withParent(('getVehicleInventoryID', 'vInvID'))
class GrinchQueueCtx(QueueCtx):

    def __init__(self, vehInvID, waitingID=''):
        super(GrinchQueueCtx, self).__init__(entityType=QUEUE_TYPE.GRINCH, waitingID=waitingID)
        self.__vehInvID = vehInvID
        return

    def getVehicleInventoryID(self):
        return self.__vehInvID
