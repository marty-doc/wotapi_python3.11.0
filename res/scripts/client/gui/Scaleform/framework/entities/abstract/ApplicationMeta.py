# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/framework/entities/abstract/ApplicationMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class ApplicationMeta(BaseDAAPIComponent):

    def setLoaderMgr(self, mgr):
        self._printOverrideError('setLoaderMgr')
        return

    def setGlobalVarsMgr(self, mgr):
        self._printOverrideError('setGlobalVarsMgr')
        return

    def setSoundMgr(self, mgr):
        self._printOverrideError('setSoundMgr')
        return

    def setCursorMgr(self, mgr):
        self._printOverrideError('setCursorMgr')
        return

    def setContainerMgr(self, mgr):
        self._printOverrideError('setContainerMgr')
        return

    def setContextMenuMgr(self, mgr):
        self._printOverrideError('setContextMenuMgr')
        return

    def setPopoverMgr(self, mgr):
        self._printOverrideError('setPopoverMgr')
        return

    def setColorSchemeMgr(self, mgr):
        self._printOverrideError('setColorSchemeMgr')
        return

    def setEventLogMgr(self, mgr):
        self._printOverrideError('setEventLogMgr')
        return

    def setTooltipMgr(self, mgr):
        self._printOverrideError('setTooltipMgr')
        return

    def setVoiceChatMgr(self, mgr):
        self._printOverrideError('setVoiceChatMgr')
        return

    def setUtilsMgr(self, mgr):
        self._printOverrideError('setUtilsMgr')
        return

    def setTweenMgr(self, mgr):
        self._printOverrideError('setTweenMgr')
        return

    def setGameInputMgr(self, mgr):
        self._printOverrideError('setGameInputMgr')
        return

    def setCacheMgr(self, mgr):
        self._printOverrideError('setCacheMgr')
        return

    def setTextMgr(self, mgr):
        self._printOverrideError('setTextMgr')
        return

    def setTutorialMgr(self, mgr):
        self._printOverrideError('setTutorialMgr')
        return

    def setImageManager(self, mgr):
        self._printOverrideError('setImageManager')
        return

    def setGraphicsOptimizationManager(self, mgr):
        self._printOverrideError('setGraphicsOptimizationManager')
        return

    def setUILoggerMgr(self, mgr):
        self._printOverrideError('setUILoggerMgr')
        return

    def handleGlobalKeyEvent(self, command):
        self._printOverrideError('handleGlobalKeyEvent')
        return

    def onAsInitializationCompleted(self):
        self._printOverrideError('onAsInitializationCompleted')
        return

    def as_isDAAPIInitedS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_isDAAPIInited()
        return

    def as_populateS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_populate()
        return

    def as_disposeS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_dispose()
        return

    def as_registerManagersS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_registerManagers()
        return

    def as_loadLibrariesS(self, list):
        if self._isDAAPIInited():
            return self.flashObject.as_loadLibraries(list)
        return

    def as_updateStageS(self, w, h, scale):
        if self._isDAAPIInited():
            return self.flashObject.as_updateStage(w, h, scale)
        return

    def as_blurBackgroundViewsS(self, ownLayer, blurAnimRepeatCount, blurRadius):
        if self._isDAAPIInited():
            return self.flashObject.as_blurBackgroundViews(ownLayer, blurAnimRepeatCount, blurRadius)
        return

    def as_unblurBackgroundViewsS(self):
        if self._isDAAPIInited():
            return self.flashObject.as_unblurBackgroundViews()
        return

    def as_setMouseEventsEnabledS(self, enabled):
        if self._isDAAPIInited():
            return self.flashObject.as_setMouseEventsEnabled(enabled)
        return
