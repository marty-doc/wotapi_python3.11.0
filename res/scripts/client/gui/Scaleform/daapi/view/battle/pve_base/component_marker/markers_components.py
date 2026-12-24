# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/battle/pve_base/component_marker/markers_components.py
from __future__ import absolute_import
import ResMgr
from chat_commands_consts import MarkerType
from gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components import BaseMinimapMarkerComponent, World2DActionMarkerComponent, ComponentBitMask, World2DLocationMarkerComponent
from gui.impl.backport import getIntegralFormat

class PveAttackDirectionComponent(BaseMinimapMarkerComponent):

    @classmethod
    def configReader(cls, section):
        config = super(PveAttackDirectionComponent, cls).configReader(section)
        config.update({'bitmapName': (section.readString('bitmapName', '')), 
           'isFlipped': (section.readBool('isFlipped', False))})
        return config

    def _setupMarker(self, gui, **kwargs):
        super(PveAttackDirectionComponent, self)._setupMarker(gui, **kwargs)
        gui.invoke(self._componentID, 'setArrow', self._config['bitmapName'], self._config['isFlipped'])
        isReconnect = kwargs.get('isReconnect', False)
        if not isReconnect:
            gui.invoke(self._componentID, 'animate')
        return


class PveAttackDirectionMinimapComponent(PveAttackDirectionComponent):

    @property
    def maskType(self):
        return ComponentBitMask.MINIMAP_MARKER


class PveAttackDirectionFullscreenMapComponent(PveAttackDirectionComponent):

    @property
    def maskType(self):
        return ComponentBitMask.FULLSCREEN_MAP_MARKER


class PveFlagMinimapComponent(BaseMinimapMarkerComponent):

    def _setupMarker(self, gui, **kwargs):
        isReconnect = kwargs.get('isReconnect', False)
        if not isReconnect:
            gui.invoke(self._componentID, 'animate')
        return

    @property
    def maskType(self):
        return ComponentBitMask.MINIMAP_MARKER


class PveFlagFullscreenMapComponent(BaseMinimapMarkerComponent):

    def _setupMarker(self, gui, **kwargs):
        isReconnect = kwargs.get('isReconnect', False)
        if not isReconnect:
            gui.invoke(self._componentID, 'animate')
        return

    @property
    def maskType(self):
        return ComponentBitMask.FULLSCREEN_MAP_MARKER


class PveTargetFlagMinimapComponent(BaseMinimapMarkerComponent):

    @property
    def maskType(self):
        return ComponentBitMask.MINIMAP_MARKER


class PveTargetFlagFullscreenMapComponent(BaseMinimapMarkerComponent):

    @property
    def maskType(self):
        return ComponentBitMask.FULLSCREEN_MAP_MARKER


class PveFlagLocationMarkerComponent(World2DLocationMarkerComponent):

    def _setupMarker(self, gui, **kwargs):
        super(PveFlagLocationMarkerComponent, self)._setupMarker(gui, **kwargs)
        gui.invokeMarker(self.componentID, 'stopAnimation')
        return

    @property
    def bcMarkerType(self):
        return MarkerType.NON_INTERACTIVE


class PveFlagVehicleMarkerComponent(World2DActionMarkerComponent):

    def __init__(self, *args, **kwargs):
        super(PveFlagVehicleMarkerComponent, self).__init__(*args, **kwargs)
        self._vehicleMarkerGUI = None
        return

    @classmethod
    def configReader(cls, section):
        config = super(PveFlagVehicleMarkerComponent, cls).configReader(section)
        config.update({'symbolIndex': (section.readInt('symbolIndex', 0)), 
           'symbolOffset': (section.readInt('symbolOffset', 0))})
        return config

    def attachGUI(self, guiProvider, **kwargs):
        self._vehicleMarkerGUI = guiProvider.getVehicleMarkerPlugin()
        return super(PveFlagVehicleMarkerComponent, self).attachGUI(guiProvider, **kwargs)

    def update(self, distance, *args, **kwargs):
        super(PveFlagVehicleMarkerComponent, self).update(distance, *args, **kwargs)
        self._updateDistance(distance)
        return

    def clear(self):
        super(PveFlagVehicleMarkerComponent, self).clear()
        self._vehicleMarkerGUI = None
        return

    def _setupMarker(self, gui, **kwargs):
        super(PveFlagVehicleMarkerComponent, self)._setupMarker(gui, **kwargs)
        self._insertSymbol()
        return

    def _deleteMarker(self):
        self._removeSymbol()
        super(PveFlagVehicleMarkerComponent, self)._deleteMarker()
        return

    def _getVehicleMarker(self):
        if self._vehicleMarkerGUI:
            return self._vehicleMarkerGUI.getVehicleMarker(self._targetID)
        else:
            return

    def _insertSymbol(self):
        vehicleMarker = self._getVehicleMarker()
        if vehicleMarker:
            self._vehicleMarkerGUI.invokeMarker(vehicleMarker.getMarkerID(), 'insertSymbol', self._config['symbol'], self._config['symbolIndex'], self._config['symbolOffset'])
            self._vehicleMarkerGUI.invokeMarker(vehicleMarker.getMarkerID(), 'callInsertedSymbolMethod', self._config['symbol'], 'setMeters', self._METERS_STRING)
        return

    def _removeSymbol(self):
        vehicleMarker = self._getVehicleMarker()
        if vehicleMarker:
            self._vehicleMarkerGUI.invokeMarker(vehicleMarker.getMarkerID(), 'removeSymbol', self._config['symbol'])
        return

    def _updateDistance(self, distance):
        vehicleMarker = self._getVehicleMarker()
        if vehicleMarker:
            self._vehicleMarkerGUI.invokeMarker(vehicleMarker.getMarkerID(), 'callInsertedSymbolMethod', self._config['symbol'], 'setDistance', getIntegralFormat(distance))
        return


class PveAnimatedFlagMarkerComponent(World2DLocationMarkerComponent):

    @property
    def bcMarkerType(self):
        return MarkerType.NON_INTERACTIVE
