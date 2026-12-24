# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/account_completion/common/name_presenter.py
import typing
from wg_async import wg_async, wg_await
from helpers import dependency
from skeletons.gui.platform.wgnp_controllers import IWGNPDemoAccRequestController
if typing.TYPE_CHECKING:
    from typing import Callable
    from gui.platform.wgnp.demo_account.request import ValidateNicknameParams

class ValidationRequestWrapper(object):
    __slots__ = ('_isDisposed', )
    _wgnpDemoAccCtrl = dependency.descriptor(IWGNPDemoAccRequestController)
    _instances = list()

    def __init__(self):
        super(ValidationRequestWrapper, self).__init__()
        self._isDisposed = False
        return

    @wg_async
    def process(self, name, callback):
        self._isDisposed = False
        response = yield wg_await(self._wgnpDemoAccCtrl.validateNickname(name))
        if not self._isDisposed:
            callback(response)
        ValidationRequestWrapper.utilize(self)
        return

    def dispose(self):
        self._isDisposed = True
        return

    @staticmethod
    def create():
        if ValidationRequestWrapper._instances:
            return ValidationRequestWrapper._instances.pop()
        return ValidationRequestWrapper()

    @staticmethod
    def utilize(wrapper):
        if wrapper not in ValidationRequestWrapper._instances:
            ValidationRequestWrapper._instances.append(wrapper)
        return
