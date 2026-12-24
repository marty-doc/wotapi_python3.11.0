# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/hangar/presenters/main_plugins_presenter.py
from __future__ import absolute_import
import logging
from gui.impl.gen.view_models.views.lobby.hangar.main_plugins_model import MainPluginsModel
from gui.impl.pub.view_component import ViewComponent
_logger = logging.getLogger(__name__)

class MainPluginsPresenter(ViewComponent[MainPluginsModel]):

    def __init__(self):
        super(MainPluginsPresenter, self).__init__(model=MainPluginsModel)
        return

    @property
    def viewModel(self):
        return super(MainPluginsPresenter, self).getViewModel()
