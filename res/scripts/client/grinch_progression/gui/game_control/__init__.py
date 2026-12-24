# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch_progression/scripts/client/grinch_progression/gui/game_control/__init__.py
from __future__ import absolute_import
from gui.shared.system_factory import registerGameControllers
from grinch_progression.gui.game_control.grinch_progression_controller import GrinchProgressionController
from grinch_progression.gui.sounds.grinch_sound_controller import GrinchSoundController

def registerGrinchProgressionGameControllers():
    from grinch_progression.skeletons.game_controller import IGrinchProgressionController
    from grinch_progression.skeletons.grinch_sound_controller import IGrinchSoundController
    registerGameControllers([
     (
      IGrinchProgressionController, GrinchProgressionController, False),
     (
      IGrinchSoundController, GrinchSoundController, False)])
    return
