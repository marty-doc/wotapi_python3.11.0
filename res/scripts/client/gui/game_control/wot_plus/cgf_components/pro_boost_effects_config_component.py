# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effects_config_component.py
from __future__ import absolute_import
import CGF
from cgf_script.registration import registerComponent, ComponentProperty

@registerComponent
class ProBoostEffectsConfigComponent(object):
    domain = CGF.Domain.ClientEditor
    editorTitle = 'Pro Boost Effects Config'
    category = 'Hangar'
    vseVisible = False
    activationPrefab = ComponentProperty(type=CGF.PropertyType.String, value='', editorName='Activation prefab', annotations={'path': '*.prefab'})
    deactivationPrefab = ComponentProperty(type=CGF.PropertyType.String, value='', editorName='Deactivation prefab', annotations={'path': '*.prefab'})
