# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/clans/data_wrapper/stronghold_event.py
from collections import namedtuple
from gui.clans.data_wrapper.utils import FieldsCheckerMixin, fmtUnavailableValue
from shared_utils import makeTupleByDict
_StrongholdEventClanInfoData = namedtuple('_StrongholdEventClanInfoData', [
 'primetime_start', 'primetime_end'])
_StrongholdEventClanInfoData.__new__.__defaults__ = (0, 0)

class StrongholdEventClanInfoData(_StrongholdEventClanInfoData, FieldsCheckerMixin):

    @fmtUnavailableValue(fields=('primetime_start', ))
    def getPrimeTimeStart(self):
        return self.primetime_start

    @fmtUnavailableValue(fields=('primetime_end', ))
    def getPrimeTimeEnd(self):
        return self.primetime_end


_StrongholdEventConfig = namedtuple('_StrongholdEventConfig', [
 11, 12, 13, 14, 15, 
 16, 17, 18, 
 19, 20, 21, 22, 23])
_StrongholdEventConfig.__new__.__defaults__ = (
 '', [], [], '', '', 0, 0, 0, 0, 0, 0, False, [])

class StrongholdEventConfig(_StrongholdEventConfig, FieldsCheckerMixin):

    @fmtUnavailableValue(fields=('visible_start_date', ))
    def getVisibleStartDate(self):
        return self.visible_start_date

    @fmtUnavailableValue(fields=('visible_end_date', ))
    def getVisibleEndDate(self):
        return self.visible_end_date

    @fmtUnavailableValue(fields=('event_start_date', ))
    def getStartDate(self):
        return self.event_start_date

    @fmtUnavailableValue(fields=('event_end_date', ))
    def getEndDate(self):
        return self.event_end_date

    @fmtUnavailableValue(fields=('unfreeze_vehicle_roles', ))
    def getUnfreezeVehicleRoles(self):
        return self.unfreeze_vehicle_roles


_StrongholdEventSettingsData = namedtuple('_StrongholdEventClanInfoData', [
 'event_config'])
_StrongholdEventSettingsData.__new__.__defaults__ = (None, )

class StrongholdEventSettingsData(_StrongholdEventSettingsData, FieldsCheckerMixin):

    @fmtUnavailableValue(fields=('event_config', ))
    def getEventConfig(self):
        return makeTupleByDict(StrongholdEventConfig, self.event_config)

    def getStartDate(self):
        return self.getEventConfig().getStartDate()

    def getEndDate(self):
        return self.getEventConfig().getEndDate()
