# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/tooltips/account_completion_builders.py
from __future__ import absolute_import
from gui.Scaleform.genConsts.TOOLTIPS_CONSTANTS import TOOLTIPS_CONSTANTS
from gui.impl.backport.backport_tooltip import DecoratedTooltipWindow
from gui.impl.lobby.account_completion.tooltips.hangar_tooltip_view import HangarTooltipView
from gui.shared.tooltips import ToolTipBaseData
from gui.shared.tooltips import contexts
from gui.shared.tooltips.builders import TooltipWindowBuilder
__all__ = ('getTooltipBuilders', )

def getTooltipBuilders():
    return (
     TooltipWindowBuilder(TOOLTIPS_CONSTANTS.ACCOUNT_COMPLETION, None, AccountCompletionTooltipData(contexts.ToolTipContext(None))),)


class AccountCompletionTooltipData(ToolTipBaseData):

    def __init__(self, context):
        super(AccountCompletionTooltipData, self).__init__(context, TOOLTIPS_CONSTANTS.ACCOUNT_COMPLETION)
        return

    def getDisplayableData(self, email=None, ownerViewID=None, *args, **kwargs):
        return DecoratedTooltipWindow(HangarTooltipView(email), useDecorator=False, ownerViewID=ownerViewID)
