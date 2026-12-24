# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_race_status.py
from frameworks.wulf import ViewModel

class FunRaceStatus(ViewModel):
    __slots__ = ()
    FINISHED = 'finished'
    NOT_FINISHED = 'notFinished'

    def __init__(self, properties=0, commands=0):
        super(FunRaceStatus, self).__init__(properties=properties, commands=commands)
        return

    def _initialize(self):
        super(FunRaceStatus, self)._initialize()
        return
