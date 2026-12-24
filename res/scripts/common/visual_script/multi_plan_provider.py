# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/visual_script/multi_plan_provider.py
from __future__ import absolute_import
from future.utils import lmap, viewvalues
from typing import Iterable, Any
import VSE
from constants import IS_DEVELOPMENT
from soft_exception import SoftException
from visual_script.context import VScriptContext
from visual_script.plan_holder import PlanHolder
from visual_script.plan_tags import PlanTags

class MultiPlanProvider(object):
    PLAN_KEY_SEPARATOR = '#'
    LOAD_OVER_TIME = 'loadOverTime'

    def __init__(self, aspect, arenaBonusType=0):
        self._plans = {}
        self._aspect = aspect
        self._context = None
        self._planTags = PlanTags(arenaBonusType)
        return

    def destroy(self):
        return

    def getPlanNameWithKey(self, planName, key=''):
        nameWithKey = planName if key == '' else planName + self.PLAN_KEY_SEPARATOR + key
        return nameWithKey

    def reset(self):
        self.stop()
        for holder in viewvalues(self._plans):
            holder.loadState = PlanHolder.INACTIVE

        self._plans = {}
        self._context = None
        return

    def get(self, planName, key=''):
        nameWithKey = self.getPlanNameWithKey(planName, key)
        return self._plans.get(nameWithKey, PlanHolder(None, PlanHolder.INACTIVE)).plan

    def start(self):
        for holder in viewvalues(self._plans):
            holder.setOptionalInputParams(**holder.params)
            if holder.isLoaded:
                holder.plan.start(holder.params)
            holder.autoStart = True

        return

    def stop(self):
        for holder in viewvalues(self._plans):
            if holder.isLoaded:
                holder.plan.stop()
            holder.autoStart = False

        return

    def restart(self):
        for holder in viewvalues(self._plans):
            holder.setOptionalInputParams(**holder.params)
            if holder.isLoaded:
                holder.plan.stop()
                holder.plan.start(holder.params)

        return

    def pause(self):
        lmap((lambda holder: holder.plan.pause() if holder.isLoaded else None), viewvalues(self._plans))
        return

    def isLoaded(self):
        return all(holder.isLoaded or holder.isLoadCanceled for holder in viewvalues(self._plans))

    def isError(self):
        return any(holder.isError for holder in viewvalues(self._plans))

    def load(self, planNames, autoStart=False):
        self.reset()
        for entry in planNames:
            if isinstance(entry, dict):
                loadOverTime, params = self.__convertParams(entry['params'])
                self._loadPlan(entry['name'], params, False, entry.get('plan_id', ''), loadOverTime=loadOverTime)
            else:
                self._loadPlan(entry)

        return

    def __convertParams(self, inputParams):
        loadOverTime = False
        params = dict(inputParams)
        if self.LOAD_OVER_TIME in params:
            loadOverTime = params[self.LOAD_OVER_TIME] == 'true'
            del params[self.LOAD_OVER_TIME]
        return (
         loadOverTime, params)

    def startPlan(self, planName, params={}, key='', contextInstance=None, loadOverTime=False):
        self._loadPlan(planName, params, True, key, contextInstance, loadOverTime)
        return

    def stopPlan(self, planName, key=''):
        nameWithKey = self.getPlanNameWithKey(planName, key)
        if nameWithKey in self._plans.keys():
            holder = self._plans[nameWithKey]
            if holder.isLoaded:
                holder.plan.stop()
            holder.autoStart = False
        return

    def removePlan(self, planName, key=''):
        nameWithKey = self.getPlanNameWithKey(planName, key)
        if nameWithKey in list(self._plans):
            self.stopPlan(planName, key)
            del self._plans[nameWithKey]
        return

    def setOptionalInputParam(self, name, value):
        for holder in viewvalues(self._plans):
            holder.setOptionalInputParam(name, value)

        return

    def setOptionalInputParams(self, **kwargs):
        for holder in viewvalues(self._plans):
            holder.setOptionalInputParams(**kwargs)

        return

    def setContext(self, context):
        for holder in viewvalues(self._plans):
            holder.plan.setContext(context)

        self._context = context
        return

    def _loadPlan(self, planName, params={}, autoStart=False, key='', contextInstance=None, loadOverTime=False):
        nameWithKey = self.getPlanNameWithKey(planName, key)
        holder = None
        if nameWithKey in self._plans.keys():
            holder = self._plans[nameWithKey]
            holder.params = params
            holder.autoStart = autoStart
            if holder.isLoaded and autoStart:
                holder.start()
        else:
            holder = PlanHolder(VSE.Plan(), PlanHolder.LOADING, autoStart)
            holder.key = key
            holder.params = params
            if contextInstance:
                holder.plan.setContext(contextInstance)
            elif self._context is not None:
                holder.plan.setContext(self._context)
            if loadOverTime:
                holder.loadOverTime(planName, self._aspect, self._planTags.tags)
            else:
                holder.load(planName, self._aspect, self._planTags.tags)
            self._plans[nameWithKey] = holder
        return holder


class CallableProviderType:
    ARENA = 'ARENA'
    HANGAR = 'HANGAR'
    DEATH_ZONES = 'DEATH_ZONES'
    LOOT = 'LOOT'
    ENTITY = 'ENTITY'


if IS_DEVELOPMENT:

    class CallablePlanProvider(MultiPlanProvider):
        providers = {(CallableProviderType.ARENA): (set()), 
           (CallableProviderType.HANGAR): (set()), 
           (CallableProviderType.DEATH_ZONES): (set()), 
           (CallableProviderType.LOOT): (set()), 
           (CallableProviderType.ENTITY): (set())}
        plansOnLoad = {}

        def __init__(self, aspect, name, arenaBonusType=0):
            super(CallablePlanProvider, self).__init__(aspect, arenaBonusType)
            self._name = name
            self.providers.setdefault(name, set()).add(self)
            return

        def destroy(self):
            self.providers[self._name].remove(self)
            return

        def load(self, planNames, autoStart=False):
            super(CallablePlanProvider, self).load(planNames, autoStart)
            if self._name in self.plansOnLoad:
                for entry in self.plansOnLoad[self._name]:
                    if isinstance(entry, dict):
                        loadOverTime, params = self.__convertParams(entry['params'])
                        self._loadPlan(entry['name'], params, autoStart, loadOverTime=loadOverTime)
                    else:
                        self._loadPlan(entry, {}, autoStart)

            return


    def setPlansOnLoad(name, planNames):
        CallablePlanProvider.plansOnLoad[name] = planNames
        return


    def startPlan(name, planName, params={}, loadOverTime=False):
        if name not in CallablePlanProvider.providers:
            raise SoftException('Wrong provider name')
        for provider in CallablePlanProvider.providers[name]:
            provider.startPlan(planName, params, loadOverTime=loadOverTime)

        return


    def removePlan(name, planName):
        if name not in CallablePlanProvider.providers:
            raise SoftException('Wrong provider name')
        for provider in CallablePlanProvider.providers[name]:
            provider.removePlan(planName)

        return


def makeMultiPlanProvider(aspect, name, arenaBonusType=0):
    if IS_DEVELOPMENT:
        return CallablePlanProvider(aspect, name, arenaBonusType)
    return MultiPlanProvider(aspect, arenaBonusType)


class MultiPlanCache(object):

    def __init__(self, aspect):
        super(MultiPlanCache, self).__init__()
        self._plansBucket = {}
        self._aspect = aspect
        return

    def destroy(self):
        for bucket in self._plansBucket.values():
            for vsePlans in bucket:
                vsePlans.stop()
                vsePlans.destroy()

        self._plansBucket.clear()
        return

    def getPlan(self, componentName, planNamesAndParams):
        planNames = set(entry['name'] if isinstance(entry, dict) else entry for entry in planNamesAndParams)
        if componentName in self._plansBucket:
            for vsePlans in self._plansBucket[componentName]:
                if vsePlans.isLoaded() and all(not vsePlans.get(planName).isActive() for planName in planNames):
                    return vsePlans

        vsePlans = makeMultiPlanProvider(self._aspect, componentName)
        vsePlans.load(planNamesAndParams)
        self._plansBucket.setdefault(componentName, []).append(vsePlans)
        return vsePlans
