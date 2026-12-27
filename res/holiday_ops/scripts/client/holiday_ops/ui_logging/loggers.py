# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/ui_logging/loggers.py
from __future__ import absolute_import
from uilogging.base.logger import MetricsLogger
from holiday_ops.ui_logging.logging_constants import FEATURE, HOLogActions, HOObjects, HOParentScreens, ENVIRONMENT_STATE_MAPPING
from wotdecorators import noexcept

class HOLogger(MetricsLogger):
    __slots__ = ()

    def __init__(self):
        super(HOLogger, self).__init__(FEATURE)
        return


class HOTowerLogger(HOLogger):
    __slots__ = ()

    @noexcept
    def logClick(self, state):
        self.log(action=HOLogActions.CLICK, item=HOObjects.TOWER, itemState=ENVIRONMENT_STATE_MAPPING[state], parentScreen=HOParentScreens.HANGAR)
        return
