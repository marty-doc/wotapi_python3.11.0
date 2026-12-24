# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/cgf_components_common/vehicle_mechanics/stationary_reload_sequence_params_component.py
from __future__ import absolute_import
import CGF
from cgf_script.registration import ComponentProperty, registerComponent

@registerComponent
class StationaryReloadSequenceParamsComponent(object):
    category = 'Sequence'
    editorTitle = 'Stationary reload sequence params'
    domain = CGF.Domain.All
    sequencePreparingLayer = ComponentProperty(type=CGF.PropertyType.String, editorName='Sequence preparing layer', value='')
    sequenceFinishingLayer = ComponentProperty(type=CGF.PropertyType.String, editorName='Sequence finishing layer', value='')
