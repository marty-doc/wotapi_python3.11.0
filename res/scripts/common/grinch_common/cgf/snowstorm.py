# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/common/grinch_common/cgf/snowstorm.py
from __future__ import absolute_import
import CGF, Triggers
from cgf_script.registration import registerComponent, ComponentProperty

@registerComponent
class GrinchSnowstormTriggerComponent(object):
    category = 'Grinch'
    editorTitle = 'GrinchSnowstormTriggerComponent'
    domain = CGF.Domain.All
    trigger = ComponentProperty(type=CGF.PropertyType.Link, editorName='AreaTrigger', value=Triggers.AreaTriggerComponent)

    def __init__(self):
        self.enterReactionId = None
        self.exitReactionId = None
        return


@registerComponent
class GrinchSnowstormTarget(object):
    category = 'Grinch'
    editorTitle = 'GrinchSnowstormTarget'
    domain = CGF.Domain.All
