# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/cgf_components/pbs_components.py
from __future__ import absolute_import
import CGF, GenericComponents
from cgf_script.registration import registerComponent

@registerComponent
class PostBattleBoardComponent(object):
    editorTitle = 'Post-battle Board'
    serialName = 'PostBattleBoardComponent'
    domain = CGF.Domain.ClientEditor


class PostBattleSystem(CGF.System):
    PostBattleActivated = CGF.ActivateReaction(CGF.ReactRw(PostBattleBoardComponent), CGF.Rw(GenericComponents.DynamicModelComponent))
    PostBattleIterate = CGF.IterateReaction(CGF.ActiveOnly, CGF.Rw(GenericComponents.DynamicModelComponent), CGF.Has(PostBattleBoardComponent))
    Reactions = CGF.Reactions(PostBattleActivated, PostBattleIterate)

    def update(self):
        for _, dynamicComp in self.reaction(self.PostBattleActivated):
            self.onAdded(dynamicComp)

        return

    def __init__(self, *args):
        super(PostBattleSystem, self).__init__(*args)
        self._lastWrittenMapImage = None
        return

    def onAdded(self, dynamicComp):
        if self._lastWrittenMapImage:
            dynamicComp.setMaterialDiffuseMap(self._lastWrittenMapImage)
        return

    def applyArenaImage(self, mapImageName):
        self._lastWrittenMapImage = mapImageName
        postBattleIterate = self.reaction(self.PostBattleIterate)
        for dynamicComp in postBattleIterate:
            dynamicComp.setMaterialDiffuseMap(mapImageName)

        return
