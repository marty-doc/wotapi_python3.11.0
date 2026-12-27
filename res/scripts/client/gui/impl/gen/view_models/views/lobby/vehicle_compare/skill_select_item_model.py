# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_compare/skill_select_item_model.py
from enum import Enum
from gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_simple_model import SkillSimpleModel

class SkillState(Enum):
    DEFAULT = 'default'
    SELECTED = 'selected'
    DISABLED = 'disabled'


class SkillType(Enum):
    MAJOR = 'major'
    COMMON = 'common'
    BONUS = 'bonus'


class SkillSelectItemModel(SkillSimpleModel):
    __slots__ = ()

    def __init__(self, properties=5, commands=0):
        super(SkillSelectItemModel, self).__init__(properties=properties, commands=commands)
        return

    def getState(self):
        return SkillState(self._getString(4))

    def setState(self, value):
        self._setString(4, value.value)
        return

    def _initialize(self):
        super(SkillSelectItemModel, self)._initialize()
        self._addStringProperty('state')
        return
