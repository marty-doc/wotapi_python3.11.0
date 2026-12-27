# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/frameworks/wulf/py_object_binder.py


def getProxy(object_):
    if object_ is not None:
        return object_.proxy
    else:
        return


def getObject(proxy):
    if proxy is not None:
        return proxy.object
    else:
        return


class PyObjectEntity(object):
    __slots__ = ('__cppObject', '__weakref__')

    def __init__(self, cppObject=None):
        super(PyObjectEntity, self).__init__()
        self.__cppObject = None
        if cppObject is not None:
            self.bind(cppObject)
        return

    @property
    def proxy(self):
        return self.__cppObject

    def isBound(self):
        return self.__cppObject is not None

    def unbind(self):
        if self.isBound():
            self._unbind()
        return

    def bind(self, cppObject):
        if self.__cppObject == cppObject:
            return
        else:
            self.unbind()
            self.__cppObject = cppObject
            if cppObject is not None:
                self._bind(cppObject)
            return

    def _bind(self, cppObject):
        cppObject.bindPyObject(self)
        return

    def _unbind(self):
        prevCppObject = self.__cppObject
        self.__cppObject = None
        prevCppObject.unbindPyObject()
        return
