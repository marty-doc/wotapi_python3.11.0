# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/gui/fade_in_out.py
from __future__ import absolute_import
import logging
from functools import wraps
from BWUtil import AsyncReturn
from gui.impl.common.fade_manager import UseFading
from gui.shared.close_confiramtor_helper import CloseConfirmatorsHelper
from helpers import dependency
from story_mode.skeletons.story_mode_fading_controller import IStoryModeFadingController
from wg_async import wg_await, wg_async, forwardAsFuture
_logger = logging.getLogger(__name__)

class UseStoryModeFading(UseFading):
    _fadeManager = dependency.descriptor(IStoryModeFadingController)


class UseHeaderNavigationImpossible(object):

    def __call__(self, func):

        @wraps(func)
        @wg_async
        def wrapper(*args, **kwargs):

            @wg_async
            def confirmation():
                raise AsyncReturn(False)
                return

            confirmationHelper = CloseConfirmatorsHelper()
            confirmationHelper.start(confirmation)
            yield wg_await(forwardAsFuture(func(*args, **kwargs)))
            confirmationHelper.stop()
            return

        return wrapper
