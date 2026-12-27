# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/vignette_presenter.py
from __future__ import absolute_import
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.vignette_model import VignetteModel
from gui.impl.pub.view_component import ViewComponent
from gui.impl.gen import R
from helpers import dependency
from holiday_ops.skeletons.game_control import IHolidayOpsController

class VignettePresenter(ViewComponent[VignetteModel]):
    __hoController = dependency.descriptor(IHolidayOpsController)

    def __init__(self):
        super(VignettePresenter, self).__init__(model=VignetteModel)
        return

    @property
    def viewModel(self):
        return super(VignettePresenter, self).getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(VignettePresenter, self)._onLoading(*args, **kwargs)
        self.__fillModel()
        return

    def _onLoaded(self, *args, **kwargs):
        super(VignettePresenter, self)._onLoaded(*args, **kwargs)
        parent = self.getParentView()
        child = parent.getChildByPosId(R.aliases.hangar.shared.MainPlugins())
        if child is not None:
            child.viewModel.setVignettePluginPath(self.getPathToPlugin())
        return

    @classmethod
    def getPathToPlugin(cls):
        return VignetteModel.PATH

    def _getEvents(self):
        return (
         (
          self.__hoController.onStateChanged, self.__fillModel),
         (
          self.__hoController.onStateInitialized, self.__fillModel))

    def __fillModel(self):
        with self.getViewModel().transaction() as model:
            isHOHangarActive = self.__hoController.isEnabled() or self.__hoController.isSuspended()
            model.setIsHolidayOpsHangarActive(isHOHangarActive)
        return
