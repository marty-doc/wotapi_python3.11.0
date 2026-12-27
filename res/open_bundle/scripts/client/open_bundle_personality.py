# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: open_bundle/scripts/client/open_bundle_personality.py
from __future__ import absolute_import
from gui.shared.system_factory import registerScaleformLobbyPackages
from open_bundle.gui.impl.lobby import registerEventBanners
from open_bundle.skeletons import registerOpenBundleController
from open_bundle.notification import registerOpenBundleNotifications
from open_bundle.web.w2c_api import registerOpenBundleWebApi

def preInit():
    registerOpenBundleController()
    registerOpenBundleNotifications()
    registerOpenBundleWebApi()
    registerEventBanners()
    return


def init():
    registerScaleformLobbyPackages(('open_bundle.gui.impl.lobby', ))
    return


def start():
    return


def fini():
    return
