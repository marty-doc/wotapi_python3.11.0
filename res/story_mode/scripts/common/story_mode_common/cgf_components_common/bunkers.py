# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: story_mode/scripts/common/story_mode_common/cgf_components_common/bunkers.py
from __future__ import absolute_import
import CGF
from cgf_script.registration import ComponentProperty
from constants import ATTACK_REASON

class BunkerLogicComponentDescriptor(object):
    category = 'Bunker'
    editorTitle = 'Bunker Logic'
    domain = CGF.Domain.All
    destructibleEntityId = ComponentProperty(type=CGF.PropertyType.Int, editorName='Destructible Entity ID', value=0)
    transitionChild = ComponentProperty(type=CGF.PropertyType.Link, editorName='Transition', value=CGF.GameObject)
    destroyedChild = ComponentProperty(type=CGF.PropertyType.Link, editorName='Destroyed', value=CGF.GameObject)
    markerDistance = ComponentProperty(type=CGF.PropertyType.Int, editorName='Marker max distance', value=300)
    resistAttackReasons = ComponentProperty(type=CGF.PropertyType.StringList, editorName='Resist Attack Reasons', value=(
     ATTACK_REASON.RAM,
     ATTACK_REASON.BATTLESHIP,
     ATTACK_REASON.DESTROYER))
