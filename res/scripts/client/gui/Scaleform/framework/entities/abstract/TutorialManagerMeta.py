# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/framework/entities/abstract/TutorialManagerMeta.py
from gui.Scaleform.framework.entities.BaseDAAPIComponent import BaseDAAPIComponent

class TutorialManagerMeta(BaseDAAPIComponent):

    def onComponentFound(self, componentId, viewTutorialId):
        self._printOverrideError('onComponentFound')
        return

    def onComponentDisposed(self, componentId):
        self._printOverrideError('onComponentDisposed')
        return

    def onTriggerActivated(self, componentId, triggerId, state):
        self._printOverrideError('onTriggerActivated')
        return

    def onEffectCompleted(self, componentId, effectType):
        self._printOverrideError('onEffectCompleted')
        return

    def onUbTrackedVarChanged(self, viewTutorialId, botNetID, varName, value):
        self._printOverrideError('onUbTrackedVarChanged')
        return

    def as_setSystemEnabledS(self, value):
        if self._isDAAPIInited():
            return self.flashObject.as_setSystemEnabled(value)
        return

    def as_setDescriptionsS(self, descriptions):
        if self._isDAAPIInited():
            return self.flashObject.as_setDescriptions(descriptions)
        return

    def as_setCriteriaS(self, criteriaName, criteriaValue):
        if self._isDAAPIInited():
            return self.flashObject.as_setCriteria(criteriaName, criteriaValue)
        return

    def as_setTriggersS(self, componentId, triggers):
        if self._isDAAPIInited():
            return self.flashObject.as_setTriggers(componentId, triggers)
        return

    def as_showEffectS(self, viewTutorialId, componentId, effType, builderData):
        if self._isDAAPIInited():
            return self.flashObject.as_showEffect(viewTutorialId, componentId, effType, builderData)
        return

    def as_hideEffectS(self, viewTutorialId, componentId, effType, builder):
        if self._isDAAPIInited():
            return self.flashObject.as_hideEffect(viewTutorialId, componentId, effType, builder)
        return

    def as_setComponentViewCriteriaS(self, componentId, viewTutorialId):
        if self._isDAAPIInited():
            return self.flashObject.as_setComponentViewCriteria(componentId, viewTutorialId)
        return

    def as_getComponentGlobalBoundsS(self, viewTutorialId, componentID):
        if self._isDAAPIInited():
            return self.flashObject.as_getComponentGlobalBounds(viewTutorialId, componentID)
        return

    def as_getComponentPathS(self, viewTutorialId, botNetID):
        if self._isDAAPIInited():
            return self.flashObject.as_getComponentPath(viewTutorialId, botNetID)
        return

    def as_setConditionsS(self, conditions):
        if self._isDAAPIInited():
            return self.flashObject.as_setConditions(conditions)
        return

    def as_externalComponentFoundS(self, componentID, viewTutorialId, data):
        if self._isDAAPIInited():
            return self.flashObject.as_externalComponentFound(componentID, viewTutorialId, data)
        return

    def as_updateExternalComponentS(self, componentID, viewTutorialId, data):
        if self._isDAAPIInited():
            return self.flashObject.as_updateExternalComponent(componentID, viewTutorialId, data)
        return

    def as_disposeExternalComponentS(self, componentID, viewTutorialId):
        if self._isDAAPIInited():
            return self.flashObject.as_disposeExternalComponent(componentID, viewTutorialId)
        return
