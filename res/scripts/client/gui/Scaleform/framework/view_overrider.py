# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/framework/view_overrider.py
from __future__ import absolute_import
import typing, Event
from helpers import dependency
from skeletons.gui.impl import IGuiLoader
if typing.TYPE_CHECKING:
    from typing import Callable, Any, Dict, Tuple, Optional, Union
    from gui.Scaleform.framework.managers.loaders import GuiImplViewLoadParams, ViewLoadParams

class ViewOverrider(object):
    __slots__ = ('__delegates', 'onViewOverriden', '__lastOverrides')
    __gui = dependency.descriptor(IGuiLoader)

    def __init__(self):
        self.__delegates = {}
        self.__lastOverrides = {}
        self.onViewOverriden = Event.Event()
        return

    def getOverrideData(self, loadParams, *args, **kwargs):
        alias = loadParams.viewKey.alias
        for delegate in self.__delegates.get(alias, ()):
            overrideData = delegate(loadParams, *args, **kwargs)
            if overrideData and overrideData.checkCondition(*args, **kwargs):
                overrideData.prepareAdditionalParams(loadParams, *args, **kwargs)
                self.__lastOverrides[alias] = overrideData.loadParams.viewKey.alias
                self.onViewOverriden(alias, overrideData)
                return overrideData

        self.__lastOverrides.pop(alias, None)
        return

    def addOverride(self, alias, delegate):
        self.__delegates.setdefault(alias, set()).add(delegate)
        return

    def removeOverride(self, alias, delegate):
        self.__delegates.get(alias, set()).discard(delegate)
        return

    def isViewOverriden(self, alias):
        contentResId = self.__lastOverrides.get(alias)
        return contentResId is not None and self.__gui.windowsManager.getViewByLayoutID(contentResId) is not None


class OverrideData(object):
    __slots__ = ('__loadParams', '__args', '__kwargs')

    def __init__(self, loadParams, *args, **kwargs):
        self.__loadParams = loadParams
        self.__args = args
        self.__kwargs = kwargs
        return

    @property
    def loadParams(self):
        return self.__loadParams

    @property
    def args(self):
        return self.__args

    @property
    def kwargs(self):
        return self.__kwargs

    def checkCondition(self, *args, **kwargs):
        raise NotImplementedError
        return

    def prepareAdditionalParams(self, params, *args, **kwargs):
        return

    def getFadeCtx(self):
        return
