# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: battle_royale/scripts/client/battle_royale/gui/impl/battle/views/leave_battle_view.py
from __future__ import absolute_import
from gui.impl.dialogs.dialog_template import DialogTemplateView
from gui.impl.dialogs.dialog_template_button import ConfirmButton, CancelButton
from gui.impl.gen import R
from battle_royale.gui.impl.gen.view_models.views.battle.views.leave_battle_view_model import LeaveBattleViewModel

class LeaveBattleView(DialogTemplateView):
    __slots__ = ()
    LAYOUT_ID = R.views.battle_royale.battle.views.LeaveBattleView()
    VIEW_MODEL = LeaveBattleViewModel

    @property
    def viewModel(self):
        return super(LeaveBattleView, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(LeaveBattleView, self)._onLoading(*args, **kwargs)
        buttonStrings = R.strings.battle_royale_extention.leaveBattleView.confirmation
        self.addButton(ConfirmButton(label=buttonStrings.submit()))
        self.addButton(CancelButton(label=buttonStrings.cancel()))
        return
