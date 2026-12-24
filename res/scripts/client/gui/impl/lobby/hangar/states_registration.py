# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/hangar/states_registration.py
from __future__ import absolute_import
import gui.impl.lobby.hangar.states as hangar, gui.impl.lobby.hangar.playlists_states as playlists

def registerStates(machine):
    hangar.registerStates(machine)
    playlists.registerStates(machine)
    return


def registerTransitions(machine):
    hangar.registerTransitions(machine)
    return
