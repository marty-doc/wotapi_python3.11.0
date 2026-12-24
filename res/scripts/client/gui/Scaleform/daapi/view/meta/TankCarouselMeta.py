# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/TankCarouselMeta.py
from gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment import CarouselEnvironment

class TankCarouselMeta(CarouselEnvironment):

    def restoreTank(self):
        self._printOverrideError('restoreTank')
        return

    def buyTank(self):
        self._printOverrideError('buyTank')
        return

    def buySlot(self):
        self._printOverrideError('buySlot')
        return

    def buyRentPromotion(self, intCD):
        self._printOverrideError('buyRentPromotion')
        return

    def selectTelecomRentalVehicle(self, intCD):
        self._printOverrideError('selectTelecomRentalVehicle')
        return

    def getCarouselAlias(self):
        self._printOverrideError('getCarouselAlias')
        return

    def setFilter(self, id):
        self._printOverrideError('setFilter')
        return

    def as_rowCountS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_rowCount(value)
        return

    def as_setSmallDoubleCarouselS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setSmallDoubleCarousel(value)
        return

    def as_useExtendedCarouselS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_useExtendedCarousel(value)
        return

    def as_scrollToSlotS(self, slotIdx):
        if self._isDAAPIInited():
            return self.flashObject.as_scrollToSlot(slotIdx)
        return
