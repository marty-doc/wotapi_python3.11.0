# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/event_boards/settings.py


class _EventBoardSettings(object):

    def __init__(self):
        self.__minimized = {}
        return

    def isGroupMinimized(self, event):
        groupID = event.getEventID()
        if groupID in self.__minimized:
            return self.__minimized[groupID]
        return event.isFinished()

    def updateExpanded(self, event, value):
        groupID = event.getEventID()
        self.__minimized[groupID] = not value
        return


_settings = _EventBoardSettings()

def isGroupMinimized(event):
    return _settings.isGroupMinimized(event)


def expandGroup(event, isExpanded):
    _settings.updateExpanded(event, isExpanded)
    return
