# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: comp7_core/scripts/client/comp7_core/gui/impl/battle/ammunition_panel/prebattle_ammunition_panel_view.py
from __future__ import absolute_import
from comp7_core.gui.shared.tooltips.comp7_core_tooltips import getRoleEquipmentTooltipParts
from gui.impl.battle.battle_page.ammunition_panel.prebattle_ammunition_panel_view import PrebattleAmmunitionPanelView, _R_SIMPLE_TOOLTIPS
from gui.impl.pub import SimpleToolTipWindow

class Comp7CorePrebattleAmmunitionPanelView(PrebattleAmmunitionPanelView):
    __slots__ = ()

    @property
    def _modeController(self):
        raise NotImplementedError
        return

    def createToolTip(self, event):
        if event.contentID in _R_SIMPLE_TOOLTIPS:
            window = SimpleToolTipWindow(event, self.getParentWindow())
            if window is not None:
                window.load()
                window.move(event.mouse.positionX, event.mouse.positionY)
                return window
        return super(Comp7CorePrebattleAmmunitionPanelView, self).createToolTip(event)

    def updateViewVehicle(self, vehicle, fullUpdate=True):
        super(Comp7CorePrebattleAmmunitionPanelView, self).updateViewVehicle(vehicle, fullUpdate)
        roleSkill, body = getRoleEquipmentTooltipParts(vehicle, self._modeController)
        if not roleSkill:
            return
        with self.viewModel.transaction() as tx:
            tx.roleSkillSlot.setRoleSkill(roleSkill.name)
            tx.roleSkillSlot.setTooltipHeader(roleSkill.userString)
            tx.roleSkillSlot.setTooltipBody(body or '')
        return
