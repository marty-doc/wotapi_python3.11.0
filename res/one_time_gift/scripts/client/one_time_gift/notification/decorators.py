# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: one_time_gift/scripts/client/one_time_gift/notification/decorators.py
from __future__ import absolute_import
from gui.shared.notifications import NotificationGuiSettings, NotificationGroup
from messenger import g_settings
from notification.decorators import MessageDecorator
from notification.settings import NOTIFICATION_TYPE

class RewardAvailableDecorator(MessageDecorator):
    _LIFETIME_IN_MS = 30000

    def __init__(self, entityID, savedData, model, template, priority, onlyNCList):
        entity = g_settings.msgTemplates.format(template, data={'linkageData': savedData})
        settings = NotificationGuiSettings(isNotify=True, priorityLevel=priority, groupID=self.getGroup(), lifeTime=self._LIFETIME_IN_MS, onlyNCList=onlyNCList)
        super(RewardAvailableDecorator, self).__init__(entityID, entity=entity, settings=settings, model=model)
        return

    def getType(self):
        return NOTIFICATION_TYPE.OTG_REWARD_AVAILABLE

    def getSavedData(self):
        return self._entity.get('linkageData')

    def getGroup(self):
        return NotificationGroup.OFFER

    @staticmethod
    def isPinned():
        return True
