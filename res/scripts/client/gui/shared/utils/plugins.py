# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/shared/utils/plugins.py
from __future__ import absolute_import
import operator, weakref
from future.utils import viewitems, viewvalues
from debug_utils import LOG_ERROR
from shared_utils import safeForEach

class IPlugin(object):
    __slots__ = ('_parentObj', )

    def __init__(self, parentObj):
        super(IPlugin, self).__init__()
        self._parentObj = weakref.proxy(parentObj)
        return

    def init(self, *args):
        return

    def fini(self):
        self._parentObj = None
        return

    def start(self):
        return

    def stop(self):
        return

    def reset(self):
        return

    def update(self):
        return

    @property
    def parentObj(self):
        return self._parentObj

    def setAllMarkersActive(self, value):
        return


class PluginsCollection(IPlugin):
    __slots__ = ('__parentObjRef', '__plugins', '__initArgs')

    def __init__(self, parentObj):
        super(PluginsCollection, self).__init__(parentObj)
        self.__parentObjRef = weakref.ref(parentObj)
        self.__plugins = {}
        self.__initArgs = ()
        return

    def __iter__(self):
        return iter(self.__plugins)

    def addPlugins(self, plugins, autoStart=False):
        for pluginName, pluginClass in viewitems(plugins):
            if pluginName in self.__plugins:
                LOG_ERROR('Plugin with this name was already added: ', pluginName, pluginClass)
                continue
            pluginObj = pluginClass(self.__parentObjRef())
            self.__plugins[pluginName] = pluginObj
            if autoStart:
                pluginObj.init(*self.__initArgs)
                pluginObj.start()

        return

    def removePlugins(self, *names):
        for name in names:
            plugin = self.__plugins.pop(name, None)
            if plugin is not None:
                plugin.stop()
                plugin.fini()

        return

    def getPlugin(self, name):
        if name in self.__plugins:
            return self.__plugins[name]
        else:
            return

    def init(self, *args):
        self.__initArgs = args
        self._invoke('init', *args)
        return

    def fini(self):
        self._invoke('fini')
        self.__plugins.clear()
        self.__parentObjRef = None
        self.__initArgs = ()
        super(PluginsCollection, self).fini()
        return

    def start(self):
        self._invoke('start')
        return

    def stop(self):
        self._invoke('stop')
        return

    def reset(self):
        self._invoke('reset')
        return

    def update(self):
        self._invoke('update')
        return

    def _invoke(self, method, *args):
        safeForEach(operator.methodcaller(method, *args), viewvalues(self.__plugins))
        return
