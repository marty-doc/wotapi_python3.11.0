# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/impl/lobby/tooltips/simple_format_tooltip.py
from __future__ import absolute_import
from gui.impl.gen import R
from gui.impl.pub import ViewImpl
from frameworks.wulf import ViewSettings
from gui.impl.gen.view_models.windows.simple_tooltip_content_model import SimpleTooltipContentModel

class SimpleFormatTooltipView(ViewImpl):

    def __init__(self, header, body, note=''):
        settings = ViewSettings(R.views.last_stand.mono.lobby.tooltips.simple_format_tooltip(), model=SimpleTooltipContentModel())
        settings.args = (
         header, body, note)
        super(SimpleFormatTooltipView, self).__init__(settings)
        return

    @property
    def viewModel(self):
        return super(SimpleFormatTooltipView, self).getViewModel()

    def _onLoading(self, header, body, note):
        self.viewModel.setHeader(header)
        self.viewModel.setBody(body)
        self.viewModel.setNote(note)
        return
