# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7/scripts/client/comp7/gui/impl/lobby/comp7_helpers/comp7_i18n_helpers.py
from __future__ import absolute_import
from gui.impl import backport
from gui.impl.gen import R
from comp7.gui.impl.gen.view_models.views.lobby.enums import Rank, Division
RANK_MAP = {(Rank.FIRST): 'first', 
   (Rank.SECOND): 'second', 
   (Rank.THIRD): 'third', 
   (Rank.FOURTH): 'fourth', 
   (Rank.FIFTH): 'fifth', 
   (Rank.SIXTH): 'sixth'}
DIVISION_MAP = {(Division.A): 'A', 
   (Division.B): 'B', 
   (Division.C): 'C', 
   (Division.D): 'D', 
   (Division.E): 'E'}

def getRankLocale(rank):
    rankString = RANK_MAP[Rank(rank)]
    return backport.text(R.strings.comp7_ext.rank.dyn(rankString)())


def getDivisionLocale(division):
    divisionString = DIVISION_MAP[Division(division)]
    return backport.text(R.strings.comp7_ext.division.dyn(divisionString)())
