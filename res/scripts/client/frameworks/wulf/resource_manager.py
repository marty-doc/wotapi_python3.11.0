# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/frameworks/wulf/resource_manager.py
from __future__ import absolute_import
import typing
from .py_object_binder import PyObjectEntity

class ResourceManager(PyObjectEntity):

    @classmethod
    def create(cls, proxy):
        manager = ResourceManager()
        manager.bind(proxy)
        return manager

    def destroy(self):
        self.unbind()
        return

    def getTranslatedText(self, resourceID):
        return self.proxy.getTranslatedText(resourceID)

    def getImagePath(self, resourceID):
        return self.proxy.getImagePath(resourceID)

    def getSoundEffectId(self, resourceID):
        return self.proxy.getSoundEffectId(resourceID)

    def getRootNode(self):
        return self.proxy.getRootNode()
