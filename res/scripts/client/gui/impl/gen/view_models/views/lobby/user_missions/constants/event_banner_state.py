# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/constants/event_banner_state.py
from frameworks.wulf import ViewModel

class EventBannerState(ViewModel):
    __slots__ = ()
    ANNOUNCE = 'announce'
    INTRO = 'intro'
    IN_PROGRESS = 'inProgress'
    INACTIVE = 'inactive'
    FINISHED = 'finished'

    def __init__(self, properties=0, commands=0):
        super(EventBannerState, self).__init__(properties=properties, commands=commands)
        return

    def _initialize(self):
        super(EventBannerState, self)._initialize()
        return
