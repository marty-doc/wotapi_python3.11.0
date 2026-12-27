# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/VisualScriptOverrides.py
from __future__ import absolute_import
from copy import copy
import BigWorld

class VisualScriptOverrides(BigWorld.DynamicScriptComponent):

    def updateParams(self, planDefs):
        if not self.params:
            return planDefs
        result = []
        for planDef in planDefs:
            planName = planDef['name']
            planOverrides = self.params.get(planName)
            if planOverrides:
                planDef = copy(planDef)
                oldParams = planDef.get('params', {})
                newParams = copy(oldParams)
                newParams.update(planOverrides)
                planDef['params'] = newParams
            result.append(planDef)

        return result
