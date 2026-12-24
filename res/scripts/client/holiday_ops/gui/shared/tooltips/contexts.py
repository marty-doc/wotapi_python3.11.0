# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/shared/tooltips/contexts.py
from __future__ import absolute_import
from gui.shared.tooltips.contexts import HangarContext
from holiday_ops.gui.server_events import recruit_helper

class HONotRecruitedTankmanContext(HangarContext):

    def buildItem(self, recruitID):
        return recruit_helper.getHORecruitInfo(recruitID)
