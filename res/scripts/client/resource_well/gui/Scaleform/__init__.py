# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: resource_well/scripts/client/resource_well/gui/Scaleform/__init__.py
from __future__ import absolute_import
from gui.shared.system_factory import registerScaleformLobbyPackages

def registerResourceWellScaleform():
    registerScaleformLobbyPackages(('resource_well.gui.Scaleform.daapi.view.lobby', ))
    return
