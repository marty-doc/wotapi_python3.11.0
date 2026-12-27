# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/challenge/ho_challenge_office_model.py
from frameworks.wulf import Array, ViewModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.challenge.ho_challenge_action_model import HoChallengeActionModel
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.challenge.ho_challenge_story_model import HoChallengeStoryModel

class HoChallengeOfficeModel(ViewModel):
    __slots__ = ('onStartAction', 'onShowStory')

    def __init__(self, properties=2, commands=2):
        super(HoChallengeOfficeModel, self).__init__(properties=properties, commands=commands)
        return

    def getActions(self):
        return self._getArray(0)

    def setActions(self, value):
        self._setArray(0, value)
        return

    @staticmethod
    def getActionsType():
        return HoChallengeActionModel

    def getStories(self):
        return self._getArray(1)

    def setStories(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getStoriesType():
        return HoChallengeStoryModel

    def _initialize(self):
        super(HoChallengeOfficeModel, self)._initialize()
        self._addArrayProperty('actions', Array())
        self._addArrayProperty('stories', Array())
        self.onStartAction = self._addCommand('onStartAction')
        self.onShowStory = self._addCommand('onShowStory')
        return
