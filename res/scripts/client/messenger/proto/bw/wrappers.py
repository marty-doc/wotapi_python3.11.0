# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/messenger/proto/bw/wrappers.py
from __future__ import absolute_import
import time as _time
from collections import namedtuple
from past.builtins import unicode
from chat_shared import SYS_MESSAGE_IMPORTANCE
_ChannelData = namedtuple('_ChannelData', [
 7, 
 8, 
 9, 
 10, 
 11, 
 12, 
 13, 
 14, 
 15, 
 16])

class ChannelDataWrapper(_ChannelData):

    def __new__(cls, id=0, channelName='Unknown', owner=-1, ownerName='', isReadOnly=False, isSystem=False, isSecured=False, greeting='', flags=0, notifyFlags=0, **kwargs):
        return _ChannelData.__new__(cls, id, unicode(channelName, 'utf-8', errors='ignore'), owner, unicode(ownerName, 'utf-8', errors='ignore'), isReadOnly, isSystem, isSecured, greeting, flags, notifyFlags)


_ChatActionData = namedtuple('_ChatActionData', (' ').join([
 21, 
 22, 
 23, 
 24, 
 25, 
 26, 
 27, 
 28, 
 29, 
 15]))

class ChatActionWrapper(_ChatActionData):

    def __new__(cls, action=-1, channel=0, actionResponse=-1, group=0, originator=-1, originatorNickName='Unknown', requestID=-1, data=None, time=_time.time(), sentTime=_time.time(), flags=0, **kwargs):
        result = _ChatActionData.__new__(cls, action, channel, actionResponse, group, originator, unicode(originatorNickName, 'utf-8', errors='ignore'), requestID, time, sentTime, flags)
        result.data = unicode(data, 'utf-8', errors='ignore') if isinstance(data, bytes) else data
        return result


_ServiceChannelData = namedtuple('_ServiceChannelData', (' ').join([
 33, 
 34, 
 35, 
 36, 
 37, 
 38, 
 29, 
 39, 
 40, 
 41, 
 42]))

class ServiceChannelMessage(_ServiceChannelData):

    @staticmethod
    def __new__(cls, messageID=-1, user_id=-1, type=-1, importance=SYS_MESSAGE_IMPORTANCE.normal.index(), active=True, personal=False, sentTime=_time.time(), started_at=None, finished_at=None, created_at=None, data=None, **kwargs):
        return _ServiceChannelData.__new__(cls, messageID, user_id, type, importance, active, personal, sentTime, started_at, finished_at, created_at, data)

    @property
    def isHighImportance(self):
        return self.importance == SYS_MESSAGE_IMPORTANCE.high.index()

    @classmethod
    def fromChatAction(cls, chatAction, personal=False):
        kwargs = dict(chatAction['data']) if chatAction.has_key('data') else {}
        kwargs['personal'] = personal
        kwargs['sentTime'] = chatAction['sentTime']
        return ServiceChannelMessage.__new__(cls, **kwargs)
