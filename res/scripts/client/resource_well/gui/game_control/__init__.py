# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: resource_well/scripts/client/resource_well/gui/game_control/__init__.py
from __future__ import absolute_import
from gui.shared.system_factory import registerGameControllers
from resource_well.gui.game_control.resource_well_controller import ResourceWellController
from skeletons.gui.resource_well import IResourceWellController

def registerResourceWellController():
    registerGameControllers([
     (
      IResourceWellController, ResourceWellController, True)])
    return
