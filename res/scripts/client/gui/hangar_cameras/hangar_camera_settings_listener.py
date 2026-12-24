# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/hangar_cameras/hangar_camera_settings_listener.py
from helpers import dependency
from skeletons.account_helpers.settings_core import ISettingsCore
from shared_utils import BoundMethodWeakref
from .hangar_space_listener import HangarSpaceListener

class HangarCameraSettingsListener(HangarSpaceListener):
    settingsCore = dependency.descriptor(ISettingsCore)

    def __init__(self):
        super(HangarCameraSettingsListener, self).__init__()
        self.__settingHandlers = {}
        return

    def destroy(self):
        super(HangarCameraSettingsListener, self).destroy()
        self.__settingHandlers.clear()
        return

    def registerSettingHandler(self, setting, handler):
        if setting in self.__settingHandlers:
            return False
        self.__settingHandlers[setting] = BoundMethodWeakref(handler)
        return True

    def unregisterSettingsHandler(self, setting):
        if setting not in self.__settingHandlers:
            return False
        del self.__settingHandlers[setting]
        return True

    def _activate(self):
        self.settingsCore.onSettingsChanged += self.__onSettingsChanged
        return

    def _deactivate(self, inited):
        if inited:
            self.settingsCore.onSettingsChanged -= self.__onSettingsChanged
        return

    def __onSettingsChanged(self, diff):
        for setting, handler in self.__settingHandlers.iteritems():
            if setting in diff:
                handler()

        return
