# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/attachment_reward_view.py
from __future__ import absolute_import
import logging
from frameworks.wulf import WindowFlags, WindowLayer
from gui.impl.gen import R
from gui.impl.lobby.customization.customization_rarity_reward_screen.customization_rarity_reward_screen import CustomizationRarityRewardScreen
from gui.impl.pub.lobby_window import LobbyNotificationWindow
from gui.shared.view_helpers.blur_manager import CachedBlur
_logger = logging.getLogger(__name__)

class AttachmentRewardView(CustomizationRarityRewardScreen):
    _LAYOUT_ID = R.views.grinch_progression.mono.lobby.attachments_reward_view()


class AttachmentRewardWindow(LobbyNotificationWindow):
    __slots__ = ('_blur', '_args')

    def __init__(self, element, isFirstEntry):
        self._blur = None
        super(AttachmentRewardWindow, self).__init__(wndFlags=WindowFlags.WINDOW | WindowFlags.WINDOW_FULLSCREEN, content=AttachmentRewardView(element, isFirstEntry), layer=WindowLayer.OVERLAY)
        self._args = (
         element, isFirstEntry)
        return

    def isParamsEqual(self, *args):
        return self._args == args

    def _initialize(self):
        super(AttachmentRewardWindow, self)._initialize()
        self._blur = CachedBlur(enabled=True, ownLayer=self.layer - 1)
        return

    def _finalize(self):
        try:
            self._blur.fini()
        except AttributeError:
            _logger.error('[AttachmentRewardWindow] Failed to finalize blur: %r', self._blur)

        self._blur = None
        super(AttachmentRewardWindow, self)._finalize()
        return
