# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/battle/comp7_light_battle_carousel.py
from __future__ import absolute_import
from account_helpers.AccountSettings import COMP7_LIGHT_CAROUSEL_FILTER_1, COMP7_LIGHT_CAROUSEL_FILTER_2
from account_helpers.AccountSettings import COMP7_LIGHT_CAROUSEL_FILTER_CLIENT_1
from comp7_core.gui.Scaleform.daapi.view.battle.battle_carousel import PrebattleTankCarousel

class Comp7LightPrebattleTankCarousel(PrebattleTankCarousel):
    _FILTER_SERVER_SECTIONS = (
     COMP7_LIGHT_CAROUSEL_FILTER_1, COMP7_LIGHT_CAROUSEL_FILTER_2)
    _FILTER_CLIENT_SECTIONS = (COMP7_LIGHT_CAROUSEL_FILTER_CLIENT_1,)
