# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/Scaleform/daapi/view/tooltips/tankman_builders.py
from __future__ import absolute_import
from gui.Scaleform.genConsts.TOOLTIPS_CONSTANTS import TOOLTIPS_CONSTANTS
from gui.shared.tooltips import tankman
from gui.shared.tooltips.builders import DataBuilder
from holiday_ops.gui.shared.tooltips import contexts
from holiday_ops.gui.Scaleform.genConsts.TOOLTIPS_CONSTANTS import TOOLTIPS_CONSTANTS as HO_TOOLTIPS

class HONotRecruitedTankmanTooltipBuilder(DataBuilder):
    __slots__ = ()

    def __init__(self, tooltipType, linkage):
        super(HONotRecruitedTankmanTooltipBuilder, self).__init__(tooltipType, linkage, tankman.NotRecruitedTooltipData(contexts.HONotRecruitedTankmanContext()))
        return

    def _buildData(self, _advanced, invID, *args, **kwargs):
        return super(HONotRecruitedTankmanTooltipBuilder, self)._buildData(_advanced, invID)


def getTooltipBuilders():
    return (
     HONotRecruitedTankmanTooltipBuilder(HO_TOOLTIPS.HO_TANKMAN_NOT_RECRUITED, TOOLTIPS_CONSTANTS.BLOCKS_DEFAULT_UI),)
