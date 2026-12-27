# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/battle_results/presenters/wrappers.py
import operator
from functools import wraps
from helpers import dependency
from skeletons.gui.battle_results import IBattleResultsService

def ifPresenterAvailable(defReturn=None):

    def decorator(method):

        @wraps(method)
        def wrapper(view, *args, **kwargs):
            presenter = dependency.instance(IBattleResultsService).getStatsCtrl(view.arenaUniqueID)
            if presenter is not None:
                return method(view, *args, **kwargs)
            else:
                return defReturn

        return wrapper

    return decorator


def hasPresenter(defReturn=None, abortAction=None):

    @dependency.replace_none_kwargs(battleResults=IBattleResultsService)
    def decorator(method, battleResults=None):

        @wraps(method)
        def wrapper(view, *args, **kwargs):
            presenter = battleResults.getStatsCtrl(view.arenaUniqueID)
            if presenter is not None:
                return method(view, presenter=presenter, *args, **kwargs)
            else:
                if abortAction is not None:
                    return operator.methodcaller(abortAction)(view)
                return defReturn

        return wrapper

    return decorator
