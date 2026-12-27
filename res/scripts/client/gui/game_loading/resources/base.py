# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/game_loading/resources/base.py
import typing
from gui.game_loading import loggers
if typing.TYPE_CHECKING:
    from gui.game_loading.resources.models import BaseResourceModel
_logger = loggers.getResourcesLogger()

class BaseResources(object):
    __slots__ = ()

    def destroy(self, *args, **kwargs):
        self.onDisconnected()
        _logger.debug('%s destroyed.', self)
        return

    def onConnected(self, *args, **kwargs):
        _logger.debug('%s on connected called.', self)
        return

    def onDisconnected(self, *args, **kwargs):
        _logger.debug('%s on disconnected called.', self)
        return

    def reset(self, *args, **kwargs):
        _logger.debug('%s restarted.', self)
        return

    def get(self, *args, **kwargs):
        raise NotImplementedError
        return

    def __repr__(self):
        return ('<Resources:{}>').format(self.__class__.__name__)
