# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/common/tutorial/trigger_types.py
from frameworks.wulf import ViewModel

class TriggerTypes(ViewModel):
    __slots__ = ()
    CLICK_TYPE = 'click'
    CLICK_OUTSIDE_TYPE = 'clickOutside'
    ESCAPE = 'escape'
    ENABLED = 'enabled'
    DISABLED = 'disabled'
    ENABLED_CHANGE = 'enabled_change'
    VISIBLE_CHANGE = 'visible_change'

    def __init__(self, properties=0, commands=0):
        super(TriggerTypes, self).__init__(properties=properties, commands=commands)
        return

    def _initialize(self):
        super(TriggerTypes, self)._initialize()
        return
