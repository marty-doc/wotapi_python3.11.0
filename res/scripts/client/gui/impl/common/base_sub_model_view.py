# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/common/base_sub_model_view.py
from __future__ import absolute_import
import typing
from frameworks.wulf import ViewModel
from py2to3 import patched_typing
TViewModel = typing.TypeVar('TViewModel', bound=ViewModel)

class BaseSubModelView(patched_typing.Generic[TViewModel], object):
    __slots__ = ('_viewModel', '_isLoaded')

    def __init__(self, viewModel):
        self._viewModel = viewModel
        self._isLoaded = False
        return

    def isLoaded(self):
        return self._isLoaded

    def onLoading(self, *args, **kwargs):
        self._isLoaded = True
        return

    def initialize(self, *args, **kwargs):
        self._addListeners()
        return

    def update(self, *args, **kwargs):
        return

    def finalize(self):
        self._removeListeners()
        self._viewModel = None
        return

    def _addListeners(self):
        return

    def _removeListeners(self):
        return
