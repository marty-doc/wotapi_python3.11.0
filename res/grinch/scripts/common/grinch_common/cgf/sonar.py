# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/common/grinch_common/cgf/sonar.py
from __future__ import absolute_import
import CGF, Triggers
from cgf_script.registration import ComponentProperty, registerComponent

@registerComponent
class GrinchSonarComponent(object):
    category = 'Grinch'
    editorTitle = 'GrinchSonarComponent'
    domain = CGF.Domain.All

    def __init__(self):
        self.vehiclesHit = set()
        return


@registerComponent
class GrinchChainedActivationControllerComponent(object):
    category = 'Grinch'
    editorTitle = 'GrinchChainedActivationControllerComponent'
    domain = CGF.Domain.All
    duration = ComponentProperty(type=CGF.PropertyType.Float, value=0.0, editorName='duration')

    def __init__(self):
        self.delayedTimers = set()
        return


@registerComponent
class GrinchChainedActivationComponent(object):
    category = 'Grinch'
    editorTitle = 'GrinchChainedActivationComponent'
    domain = CGF.Domain.All
    order = ComponentProperty(type=CGF.PropertyType.Int, value=0, editorName='order')


@registerComponent
class GrinchSonarTriggerComponent(object):
    category = 'Grinch'
    editorTitle = 'GrinchSonarTriggerComponent'
    domain = CGF.Domain.All
    trigger = ComponentProperty(type=CGF.PropertyType.Link, editorName='AreaTrigger', value=Triggers.AreaTriggerComponent)

    def __init__(self):
        self.reactionId = None
        return
