# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/wgcg/__init__.py
from skeletons.gui.web import IWebController
from gui.wgcg.wot_shop.controller import IWotShopController
__all__ = ('getWebServicesConfig', )

def getWebServicesConfig(manager):
    from gui.wgcg.web_controller import WebController
    from gui.wgcg.wot_shop.controller import WotShopController
    ctrl = WebController()
    ctrl.init()
    manager.addInstance(IWebController, ctrl, finalizer='fini')
    manager.addInstance(IWotShopController, WotShopController(), finalizer='fini')
    return
