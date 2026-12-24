# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/login/SocialLoginView.py
from __future__ import absolute_import
import BigWorld
from gui.login.social_networks import SOCIAL_NETWORKS
from gui.Scaleform.daapi.view.login.LoginView import LoginView
from gui.Scaleform.daapi.view.login.login_modes.social_mode import SOCIAL_NETWORK_TO_DOMAIN_MAPPING

class SocialLoginView(LoginView):

    def onRegister(self, host):
        self._loginMode.doSocialLogin(SOCIAL_NETWORKS.WGNI, host, True)
        return

    def onLoginBySocial(self, socialNetworkName, serverName):
        self._loginMode.doSocialLogin(socialNetworkName, serverName, False)
        return

    def onTextLinkClick(self, socialNetworkName):
        if socialNetworkName in SOCIAL_NETWORK_TO_DOMAIN_MAPPING:
            BigWorld.wg_openWebBrowser(SOCIAL_NETWORK_TO_DOMAIN_MAPPING[socialNetworkName])
            return
        super(SocialLoginView, self).onTextLinkClick(socialNetworkName)
        return
