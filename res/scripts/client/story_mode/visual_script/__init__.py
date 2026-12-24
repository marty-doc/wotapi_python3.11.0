# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/client/story_mode/visual_script/__init__.py
from __future__ import absolute_import
from constants import IS_UE_EDITOR
from visual_script.misc import ASPECT
from visual_script.registrar import VSBlockRegistrar
g_blockRegistrar = VSBlockRegistrar(ASPECT.CLIENT, ASPECT.HANGAR)

def registerForGeneral():
    from story_mode.visual_script import voiceover_blocks, ui_blocks, arena_blocks, vehicle_blocks, enums
    g_blockRegistrar.regBlocksFromModule(voiceover_blocks)
    g_blockRegistrar.regBlocksFromModule(ui_blocks)
    g_blockRegistrar.regBlocksFromModule(arena_blocks)
    g_blockRegistrar.regBlocksFromModule(vehicle_blocks)
    g_blockRegistrar.regTypesFromModule(enums)
    return


if not IS_UE_EDITOR:
    registerForGeneral()
