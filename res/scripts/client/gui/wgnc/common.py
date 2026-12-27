# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/wgnc/common.py
import logging, typing
if typing.TYPE_CHECKING:
    from web.web_client_api import CommandHandler
_logger = logging.getLogger(__name__)

class WebHandlersContainer(object):
    _webHandlers = {}

    @classmethod
    def addWebHandler(cls, name, handler):
        cls._webHandlers[name] = handler
        return

    @classmethod
    def removeWebHandler(cls, name):
        if name in cls._webHandlers:
            del cls._webHandlers[name]
        return

    @classmethod
    def getWebHandler(cls, name):
        if name is None:
            return
        else:
            if name not in cls._webHandlers:
                _logger.warning("Cannot get web client handler by name '%s'", name)
                return
            return cls._webHandlers[name]
