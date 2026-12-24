# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/battle_results/missions_progress/progression_presenter_interface.py


class IProgressionCategoryPresenter(object):

    @classmethod
    def getPathToResource(cls):
        return NotImplementedError

    @classmethod
    def getViewAlias(cls):
        return NotImplementedError
