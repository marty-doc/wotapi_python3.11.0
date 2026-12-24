# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/markers_components.py
from __future__ import absolute_import
from chat_commands_consts import DefaultMarkerSubType
from gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components import World2DActionMarkerComponent

class Camp2DActionMarkerComponent(World2DActionMarkerComponent):

    def _setupMarker(self, gui, **kwargs):
        super(Camp2DActionMarkerComponent, self)._setupMarker(gui)
        gui.setMarkerSubType(self.componentID, DefaultMarkerSubType.ENEMY_MARKER_SUBTYPE)
        gui.setHasAnimation(self.componentID, True)
        gui.onReplyFeedbackReceived += self._updateSticky
        return True

    def _deleteMarker(self):
        gui = self._gui()
        if self._isMarkerExists and gui:
            gui.onReplyFeedbackReceived -= self._updateSticky
        super(Camp2DActionMarkerComponent, self)._deleteMarker()
        return

    def _updateSticky(self, componentID, isSticky):
        if self._componentID != componentID:
            return
        gui = self._gui()
        if self._isMarkerExists and gui:
            gui.setMarkerSticky(self.componentID, isSticky)
        return


class Magnus2DActionMarkerComponent(World2DActionMarkerComponent):

    @classmethod
    def configReader(cls, section):
        config = super(Magnus2DActionMarkerComponent, cls).configReader(section)
        config.update({'shape': ''})
        return config

    def _setupMarker(self, gui, **kwargs):
        super(Magnus2DActionMarkerComponent, self)._setupMarker(gui)
        gui.setMarkerSubType(self.componentID, DefaultMarkerSubType.ALLY_MARKER_SUBTYPE)
        gui.setMarkerAlwaysSticky(self.componentID)
        gui.setMarkerSticky(self.componentID, self._config['is_sticky'])
        return True

    def _deleteMarker(self):
        gui = self._gui()
        if gui:
            gui.removeMarkerAlwaysSticky(self.componentID)
        super(Magnus2DActionMarkerComponent, self)._deleteMarker()
        return
