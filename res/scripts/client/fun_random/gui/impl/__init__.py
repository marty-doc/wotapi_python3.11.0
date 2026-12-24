# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/impl/__init__.py
from __future__ import absolute_import
from fun_random.gui.impl.gen.view_models.views.lobby.loadout.fun_random_loadout_constants import FunRandomLoadoutConstants
from gui.impl.lobby.tank_setup.backports.tooltips import ShellTooltipBuilder
from gui.impl.lobby.tank_setup.backports.tooltips import PANEL_SLOT_TOOLTIPS

def registerFunRandomImpl():
    PANEL_SLOT_TOOLTIPS.update({(FunRandomLoadoutConstants.FUN_RANDOM_CUSTOM_SHELLS): ShellTooltipBuilder})
    return
