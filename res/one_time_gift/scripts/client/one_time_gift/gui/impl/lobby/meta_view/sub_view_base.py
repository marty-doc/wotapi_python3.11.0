# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/meta_view/sub_view_base.py
from __future__ import absolute_import
import logging
from frameworks.wulf.view.submodel_presenter import SubModelPresenter
from shared_utils import safeCall
_logger = logging.getLogger(__name__)

class SubViewBase(SubModelPresenter):

    def __init__(self, viewModel, parentView):
        self._onConfirmCallback = None
        self._onCloseCallback = None
        self._onErrorCallback = None
        self._onCloseCallbackCalled = False
        super(SubViewBase, self).__init__(viewModel, parentView)
        return

    @property
    def viewId(self):
        raise NotImplementedError
        return

    def initialize(self, onConfirmCallback=None, onCloseCallback=None, onErrorCallback=None):
        self._onConfirmCallback = onConfirmCallback
        self._onCloseCallback = onCloseCallback
        self._onErrorCallback = onErrorCallback
        self._onCloseCallbackCalled = False
        super(SubViewBase, self).initialize()
        return

    def finalize(self):
        self._onConfirmCallback = None
        self._onCloseCallback = None
        self._onErrorCallback = None
        super(SubViewBase, self).finalize()
        return

    def _onClose(self, *_):
        _logger.debug('%s._onClose', self.__class__.__name__)
        if not self._onCloseCallbackCalled:
            self._onCloseCallbackCalled = True
            safeCall(self._onCloseCallback)
            return
        _logger.debug('%s: _onCloseCallback already called', self.__class__.__name__)
        return
