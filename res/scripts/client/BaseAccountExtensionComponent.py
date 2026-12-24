# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/BaseAccountExtensionComponent.py
from __future__ import absolute_import
import BigWorld
from helpers import isPlayerAccount

class BaseAccountExtensionComponent(BigWorld.StaticScriptComponent):

    @property
    def account(self):
        return self.entity

    @property
    def base(self):
        return self.account.base

    @classmethod
    def instance(cls):
        playerAccount = BigWorld.player()
        if isPlayerAccount() and cls.__name__ in playerAccount.components:
            return getattr(playerAccount, cls.__name__, None)
        else:
            return
