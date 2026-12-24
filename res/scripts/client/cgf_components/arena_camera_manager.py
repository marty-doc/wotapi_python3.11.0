# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/cgf_components/arena_camera_manager.py
from __future__ import absolute_import
import logging, CGF
from CameraComponents import CameraComponent
_logger = logging.getLogger(__name__)

class ArenaCameraSystem(CGF.System):
    CameraActivated = CGF.ActivateReaction(CGF.TransformComponent, CGF.ReactRo(CameraComponent))
    CameraDeactivated = CGF.DeactivateReaction(CGF.ReactRo(CameraComponent))
    Reactions = CGF.Reactions(CameraActivated, CameraDeactivated)

    def __init__(self, *args):
        super(ArenaCameraSystem, self).__init__(*args)
        self.__cameras = {}
        return

    def update(self):
        for cameraComponent in self.reaction(self.CameraDeactivated):
            self.onCameraRemoved(cameraComponent)

        for transformComponent, cameraComponent in self.reaction(self.CameraActivated):
            self.onCameraAdded(cameraComponent, transformComponent)

        return

    def getCameraTransform(self, name):
        return self.__cameras.get(name)

    def onCameraAdded(self, cameraComponent, transformComponent):
        if cameraComponent.name in self.__cameras:
            _logger.warning('Camera with the same name was already added: %s', cameraComponent.name)
            return
        self.__cameras[cameraComponent.name] = transformComponent.worldTransform
        return

    def onCameraRemoved(self, cameraComponent):
        if cameraComponent.name not in self.__cameras:
            _logger.warning('Camera with the same name already removed: %s', cameraComponent.name)
            return
        else:
            self.__cameras.pop(cameraComponent.name, None)
            return
