# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/crew/container_vews/skills_training/__init__.py
import logging, typing
from gui.impl.lobby.crew.container_vews.personal_file import getPersonalFileView
_logger = logging.getLogger(__name__)
if typing.TYPE_CHECKING:
    from gui.impl.lobby.crew.container_vews.personal_file.controller import PersonalFileInteractionController

def loadSortingOrderType():
    personalFileView = getPersonalFileView()
    if personalFileView:
        ctrl = personalFileView.interactionCtrl
        return ctrl.getCrewAssistSortSelection()
    _logger.warning("Couldn't load setting because PersonalFileView is not found!")
    return 0


def saveSortingOrderType(sortingType):
    personalFileView = getPersonalFileView()
    if personalFileView:
        ctrl = personalFileView.interactionCtrl
        ctrl.setCrewAssistSortSelection(sortingType)
    else:
        _logger.warning("Couldn't save setting because PersonalFileView is not found!")
    return
