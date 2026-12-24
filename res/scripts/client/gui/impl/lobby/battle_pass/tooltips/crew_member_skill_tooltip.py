# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/battle_pass/tooltips/crew_member_skill_tooltip.py
from __future__ import absolute_import
from frameworks.wulf import ViewSettings
from gui.impl.gen import R
from gui.impl.gen.view_models.views.lobby.battle_pass.tooltips.crew_member_skill_tooltip_model import CrewMemberSkillTooltipModel
from gui.impl.pub import ViewImpl

class CrewMemberSkillTooltip(ViewImpl):
    __slots__ = ()

    def __init__(self, *args, **kwargs):
        settings = ViewSettings(R.views.mono.battle_pass.tooltips.crew_member_skill())
        settings.args = args
        settings.kwargs = kwargs
        settings.model = CrewMemberSkillTooltipModel()
        super(CrewMemberSkillTooltip, self).__init__(settings)
        return

    @property
    def viewModel(self):
        return super(CrewMemberSkillTooltip, self).getViewModel()

    def _onLoading(self, name, isZero, hasZeroPerk):
        with self.viewModel.transaction() as model:
            model.setName(name)
            model.setIsZero(isZero)
            model.setHasZeroPerk(hasZeroPerk)
        return
