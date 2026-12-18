# Embedded file name: resource_well/scripts/client/resource_well/gui/Scaleform/__init__.py
from __future__ import absolute_import
from gui.shared.system_factory import registerScaleformLobbyPackages

def registerResourceWellScaleform():
    registerScaleformLobbyPackages(('resource_well.gui.Scaleform.daapi.view.lobby',))