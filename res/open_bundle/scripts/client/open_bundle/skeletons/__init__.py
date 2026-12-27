# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: open_bundle/scripts/client/open_bundle/skeletons/__init__.py
from __future__ import absolute_import
from gui.shared.system_factory import registerGameControllers
from open_bundle.gui.game_control.open_bundle_controller import OpenBundleController
from open_bundle.skeletons.open_bundle_controller import IOpenBundleController

def registerOpenBundleController():
    registerGameControllers([
     (
      IOpenBundleController, OpenBundleController, False)])
    return
