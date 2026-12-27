# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/game_loading/state_machine/models.py
from gui.game_loading.resources.consts import Milestones
from gui.game_loading.resources.models import StatusTextModel
from gui.game_loading.state_machine.const import ContentState

class ImageViewSettingsModel(object):
    __slots__ = ('showVfx', 'contentState', 'ageRatingPath', 'info', 'showSmallLogo',
                 'minimalDuration')

    def __init__(self, showVfx=True, contentState=ContentState.INVISIBLE, ageRatingPath='', info='', showSmallLogo=True, minimalDuration=0.0):
        self.showVfx = showVfx
        self.contentState = contentState
        self.ageRatingPath = ageRatingPath
        self.info = info
        self.showSmallLogo = showSmallLogo
        self.minimalDuration = minimalDuration
        return

    def __repr__(self):
        return ('<ImageViewSettingsModel(vfx={}, contentState={}, ageRatingPath={}, info={}, showSmallLogo={}, minimalDuration={})>').format(self.showVfx, self.contentState, self.ageRatingPath, self.info, self.showSmallLogo, self.minimalDuration)


class ProgressSettingsModel(object):
    __slots__ = ('startPercent', 'limitPercent', 'ticksInProgress', 'minTickTimeSec')

    def __init__(self, startPercent, limitPercent, ticksInProgress, minTickTimeSec):
        self.startPercent = startPercent
        self.limitPercent = limitPercent
        self.ticksInProgress = ticksInProgress
        self.minTickTimeSec = minTickTimeSec
        return

    def __repr__(self):
        return ('<ProgressBarSettingsModel(start={}, limit={}, ticks={}, minTickTimeSec={})>').format(self.startPercent, self.limitPercent, self.ticksInProgress, self.minTickTimeSec)


class LoadingMilestoneModel(object):
    __slots__ = ('name', 'percent', 'forceApply', 'status')

    def __init__(self, name, percent, forceApply, status):
        self.name = name
        self.percent = percent
        self.forceApply = forceApply
        self.status = status
        return

    def __repr__(self):
        return ('<LoadingMilestoneModel(name={}, percent={}, forceApply={}, status={}>').format(self.name, self.percent, self.forceApply, self.status)
