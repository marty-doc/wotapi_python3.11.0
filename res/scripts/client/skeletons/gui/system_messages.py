# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/skeletons/gui/system_messages.py


class ISystemMessages(object):

    def init(self):
        raise NotImplementedError
        return

    def destroy(self):
        raise NotImplementedError
        return

    @property
    def proto(self):
        raise NotImplementedError
        return

    def pushMessage(self, text, type, priority=None, messageData=None, savedData=None):
        raise NotImplementedError
        return

    def pushI18nMessage(self, key, *args, **kwargs):
        raise NotImplementedError
        return
