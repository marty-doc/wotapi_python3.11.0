# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/friend_challenge/ho_friend_challenge_view_model.py
from frameworks.wulf import Array
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.base.ho_scene_rotatable_view import HoSceneRotatableView
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.views.friend_challenge.friend_challenge_card_model import FriendChallengeCardModel

class HoFriendChallengeViewModel(HoSceneRotatableView):
    __slots__ = ()

    def __init__(self, properties=3, commands=2):
        super(HoFriendChallengeViewModel, self).__init__(properties=properties, commands=commands)
        return

    def getChallengeList(self):
        return self._getArray(1)

    def setChallengeList(self, value):
        self._setArray(1, value)
        return

    @staticmethod
    def getChallengeListType():
        return FriendChallengeCardModel

    def getFriendName(self):
        return self._getString(2)

    def setFriendName(self, value):
        self._setString(2, value)
        return

    def _initialize(self):
        super(HoFriendChallengeViewModel, self)._initialize()
        self._addArrayProperty('challengeList', Array())
        self._addStringProperty('friendName', '')
        return
