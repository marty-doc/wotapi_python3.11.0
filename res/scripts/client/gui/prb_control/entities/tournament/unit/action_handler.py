# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/prb_control/entities/tournament/unit/action_handler.py
from gui.prb_control.events_dispatcher import g_eventDispatcher
from gui.prb_control.entities.stronghold.unit.actions_handler import StrongholdActionsHandler

class TournamentActionsHandler(StrongholdActionsHandler):

    def showGUI(self):
        g_eventDispatcher.showTournamentWindow()
        return
