# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/crew/container_vews/personal_file/__init__.py
import typing
from helpers.dependency import replace_none_kwargs
from gui.impl.gen import R
from skeletons.gui.impl import IGuiLoader
if typing.TYPE_CHECKING:
    from gui.impl.lobby.crew.container_vews.personal_file.personal_file_view import PersonalFileView

@replace_none_kwargs(uiLoader=IGuiLoader)
def getPersonalFileView(uiLoader=None):
    return uiLoader.windowsManager.getViewByLayoutID(R.views.lobby.crew.personal_case.PersonalFileView())
