# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/account_helpers/settings_core/settings_disable/aop.py
from __future__ import absolute_import
from future.utils import viewitems
from typing import TYPE_CHECKING
from helpers import aop
if TYPE_CHECKING:
    from typing import Dict, Sequence

class _FlashDisableSettingsAspect(aop.Aspect):

    def __init__(self, settings):
        super(_FlashDisableSettingsAspect, self).__init__()
        self.__disabledSettings = settings
        return

    def atCall(self, cd):
        for itemId, guiPath in viewitems(self.__disabledSettings):
            self.__disableControl(cd, itemId, guiPath)

        return

    def __disableControl(self, cd, itemId, guiPath):
        page = ''
        subpage = ''
        pathLen = len(guiPath)
        if pathLen == 1:
            page = guiPath[0]
        elif pathLen == 2:
            page, subpage = guiPath
        cd.self.as_disableControlS(page, itemId, subpage)
        return


class DisableCameraSettingsFlashPointcut(aop.Pointcut):

    def __init__(self, settings):
        aop.Pointcut.__init__(self, 'gui.Scaleform.daapi.view.common.settings.SettingsWindow', 'SettingsWindow', 'as_setDataS')
        self.addAspect(_FlashDisableSettingsAspect, settings=settings)
        return


class DisableAltModeTogglePointcut(aop.Pointcut):

    def __init__(self):
        super(DisableAltModeTogglePointcut, self).__init__('AvatarInputHandler.control_modes', 'ArcadeControlMode', '^__activateAlternateMode$')
        return
