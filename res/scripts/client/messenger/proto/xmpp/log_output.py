# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/messenger/proto/xmpp/log_output.py
from __future__ import absolute_import
from future.utils import viewitems, viewvalues
from debug_utils import LOG_DEBUG, LOG_WARNING, LOG_ERROR

class CLIENT_LOG_AREA(object):
    GLOOX_SOURCE, GLOOX_XML, PY_WRAPPER, CONNECTION, LOGIN, TOKEN, ROSTER, GROUP, SETTINGS, GENERIC, SYNC, BLOCK_LIST, RESOURCE, SUBSCRIPTION, MESSAGE, OBSOLETE = range(16)


CLIENT_LOG_AREA_NAMES = {v: k for k, v in viewitems(CLIENT_LOG_AREA.__dict__) if not k.startswith('_')}

class ILogOutput(object):

    def debug(self, area, message, *args, **kwargs):
        return

    def warning(self, area, message, *args, **kwargs):
        return

    def error(self, area, message, *args, **kwargs):
        return

    def clear(self):
        return


class ConsoleLogOutput(ILogOutput):

    def debug(self, area, message, *args):
        if area != CLIENT_LOG_AREA.GLOOX_XML:
            LOG_DEBUG(self.__makeHeader(area, message), *args)
        return

    def warning(self, area, message, *args):
        if area != CLIENT_LOG_AREA.GLOOX_XML:
            LOG_WARNING(self.__makeHeader(area, message), *args)
        return

    def error(self, area, message, *args):
        if area != CLIENT_LOG_AREA.GLOOX_XML:
            LOG_ERROR(self.__makeHeader(area, message), *args)
        return

    def __makeHeader(self, area, message):
        name = CLIENT_LOG_AREA_NAMES.get(area, 'N/A')
        return ('XMPP_PY::{0}. {1}').format(name, message)


class _LogOutputDecorator(ILogOutput):
    __slots__ = ('__outputs', )

    def __init__(self):
        super(_LogOutputDecorator, self).__init__()
        self.__outputs = {'console': (ConsoleLogOutput())}
        return

    def addOutput(self, name, output):
        if name not in self.__outputs:
            self.__outputs[name] = output
        return

    def removeOutput(self, name):
        if name in self.__outputs:
            self.__outputs.pop(name)
        return

    def getOutput(self, name):
        output = None
        if name in self.__outputs:
            output = self.__outputs[name]
        return output

    def debug(self, area, message, *args):
        for output in viewvalues(self.__outputs):
            output.debug(area, message, *args)

        return

    def warning(self, area, message, *args):
        for output in viewvalues(self.__outputs):
            output.warning(area, message, *args)

        return

    def error(self, area, message, *args):
        for output in viewvalues(self.__outputs):
            output.error(area, message, *args)

        return

    def clear(self):
        for output in viewvalues(self.__outputs):
            output.clear()

        return


g_logOutput = _LogOutputDecorator()
