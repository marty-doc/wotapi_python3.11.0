# Embedded file name: scripts/common/visual_script/pve_battle_hud_blocks.py
from __future__ import absolute_import
from visual_script.block import Meta

class PVEBattleHUDMeta(Meta):

    @classmethod
    def blockColor(cls):
        return 16742912

    @classmethod
    def blockCategory(cls):
        return 'Event HUD'

    @classmethod
    def blockIcon(cls):
        return ':vse/blocks/hint'