# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/frameworks_common/state_machine/node.py
from __future__ import absolute_import
import weakref
from typing import TYPE_CHECKING
from .exceptions import NodeError
if TYPE_CHECKING:
    import typing

class Node(object):
    __counter = 0
    __slots__ = ('__weakref__', '__id', '__parent', '__children')

    def __init__(self):
        super(Node, self).__init__()
        self.__id = self.__genID()
        self.__parent = lambda : None
        self.__children = []
        return

    def __repr__(self):
        return ('{}(id={})').format(self.__class__.__name__, self.__id)

    def clear(self):
        self.__parent = lambda : None
        while self.__children:
            children = self.__children.pop()
            children.clear()

        return

    def getNodeID(self):
        return self.__id

    def getParent(self):
        return self.__parent()

    def getChildren(self, filter_=None):
        return list(filter(filter_, self.__children))

    def getChildByIndex(self, index):
        if 0 <= index < len(self.__children):
            return self.__children[index]
        else:
            return

    def addChild(self, child):
        self._addChild(child)
        return

    def removeChild(self, child):
        self._removeChild(child)
        return

    def visitInOrder(self, filter_=None):
        if filter_ is None or filter_(self):
            yield self
        for child in self.getChildren(filter_=filter_):
            for item in child.visitInOrder(filter_=filter_):
                yield item

        return

    def _addChild(self, child):
        if child is None:
            raise NodeError('Child is not defined')
        if not isinstance(child, Node):
            raise NodeError('Child must extend Node class')
        if child.getParent() is not None:
            raise NodeError('Parent is already added')
        child.__parent = weakref.ref(self)
        if child not in self.__children:
            self.__children.append(child)
        return

    def _removeChild(self, child):
        if child is None:
            raise NodeError('Child is not defined')
        if not isinstance(child, Node):
            raise NodeError('Child must extend Node class')
        if child in self.__children:
            self.__children.remove(child)
            child.clear()
        return

    @classmethod
    def __genID(cls):
        cls.__counter += 1
        return cls.__counter
