# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/prebattle_hints/__init__.py
from gui.prebattle_hints.controller import PrebattleHintsController
from gui.prebattle_hints.newbie_controller import NewbiePrebattleHintsController
from skeletons.gui.prebattle_hints.controller import IPrebattleHintsController
from skeletons.gui.prebattle_hints.newbie_controller import INewbiePrebattleHintsController

def controllersConfig(manager):
    manager.addInstance(IPrebattleHintsController, PrebattleHintsController(), finalizer='fini')
    manager.addInstance(INewbiePrebattleHintsController, NewbiePrebattleHintsController(), finalizer='fini')
    return
