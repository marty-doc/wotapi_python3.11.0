# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/page/footer/platoon_member_model.py
from frameworks.wulf import ViewModel

class PlatoonMemberModel(ViewModel):
    __slots__ = ()
    READY = 'ready'
    NOT_READY = 'notReady'
    IN_BATTLE = 'inBattle'
    SEARCHING = 'searching'
    EMPTY = 'empty'

    def __init__(self, properties=1, commands=0):
        super(PlatoonMemberModel, self).__init__(properties=properties, commands=commands)
        return

    def getState(self):
        return self._getString(0)

    def setState(self, value):
        self._setString(0, value)
        return

    def _initialize(self):
        super(PlatoonMemberModel, self)._initialize()
        self._addStringProperty('state', '')
        return
