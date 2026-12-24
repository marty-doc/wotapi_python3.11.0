# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/cgf_components_common/vehicle_mechanics/staged_jet_boosters.py
from __future__ import absolute_import
import CGF
from cgf_script.registration import ComponentProperty

class StagedJetBoostersControllerDescriptor(object):
    category = 'Vehicle Mechanics'
    editorTitle = 'Staged Jet Boosters Controller'
    domain = CGF.Domain.All
    left = ComponentProperty(CGF.PropertyType.Link, editorName='Left Rocket', value=CGF.GameObject)
    right = ComponentProperty(CGF.PropertyType.Link, editorName='Right Rocket', value=CGF.GameObject)
    stateController = ComponentProperty(CGF.PropertyType.Link, editorName='State Controller', value=CGF.GameObject)
