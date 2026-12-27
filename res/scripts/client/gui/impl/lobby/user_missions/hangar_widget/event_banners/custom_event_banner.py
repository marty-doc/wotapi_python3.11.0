# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/custom_event_banner.py
from __future__ import absolute_import
import typing
from gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner import BaseEventBanner
if typing.TYPE_CHECKING:
    from gui.impl.gen.view_models.views.lobby.user_missions.widget.event_banner_model import EventBannerModel

class CustomEventBanner(BaseEventBanner):

    @classmethod
    def getPluginPath(cls):
        raise NotImplementedError
        return

    def fillModel(self, model):
        super(CustomEventBanner, self).fillModel(model)
        model.setPluginPath(self.getPluginPath())
        return
