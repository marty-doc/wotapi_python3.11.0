# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: frontline/scripts/client/frontline/gui/frontline_skill_packer.py
from __future__ import absolute_import
import typing
from frontline.gui.impl.gen.view_models.views.lobby.views.skill_base_model import SkillBaseModel
if typing.TYPE_CHECKING:
    from frameworks.wulf import Array
    from gui.game_control.epic_meta_game_ctrl import EpicMetaGameSkill

def packBaseSkills(skills, skillsData):
    for skillData in skillsData:
        skill = SkillBaseModel()
        packSkillBaseModel(skill, skillData)
        skills.addViewModel(skill)

    return


def packSkillBaseModel(skill, skillData):
    skillInfo = skillData.getSkillInfo()
    skill.setId(skillData.skillID)
    skill.setIcon(skillInfo.icon)
    skill.setName(skillInfo.name)
    return
