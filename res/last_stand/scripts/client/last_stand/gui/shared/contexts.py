# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: last_stand/scripts/client/last_stand/gui/shared/contexts.py
from __future__ import absolute_import
from gui.shared.tooltips.contexts import CarouselContext

class EventVehicleContext(CarouselContext):

    def __init__(self, fieldsToExclude=None):
        super(EventVehicleContext, self).__init__(fieldsToExclude)
        self.__isShort = False
        return

    def buildItem(self, intCD, isShort=False):
        self.__isShort = isShort
        return self.itemsCache.items.getItemByCD(int(intCD))

    def getParams(self):
        return {'isShort': (self.__isShort)}
