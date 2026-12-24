# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/account_dashboard/features/base.py
import typing
if typing.TYPE_CHECKING:
    from typing import Union
    from gui.impl.gen.view_models.views.lobby.account_dashboard.account_dashboard_model import AccountDashboardModel

class FeatureItem(object):

    def __init__(self, viewModel):
        self._viewModel = viewModel
        return

    def initialize(self, *args, **kwargs):
        return

    def finalize(self):
        self._viewModel = None
        return

    def createToolTipContent(self, event, contentID):
        return

    def createPopOverContent(self, event):
        return

    def _fillModel(self, model):
        raise NotImplementedError
        return

    def fill(self, ctx=None):
        if ctx is None:
            with self._viewModel.transaction() as tx:
                self._fillModel(tx)
        else:
            self._fillModel(ctx)
        return

    def getViewModel(self):
        return self._viewModel
