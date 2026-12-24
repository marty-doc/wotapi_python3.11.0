# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: grinch/scripts/client/grinch/cgf/capturable_point.py
from __future__ import absolute_import
import BigWorld, CGF
from Math import Vector3, Matrix
from constants import IS_EDITOR
if IS_EDITOR:

    class GrinchCapturablePointComponent(object):
        pass


else:
    from GrinchCapturablePointComponent import GrinchCapturablePointComponent
Y_MARKER_OFFSET = 40

def getCapturablePointTransform(name):
    spaceID = BigWorld.player().spaceID
    query = CGF.query(spaceID, CGF.GameObject, GrinchCapturablePointComponent, CGF.TransformComponent)
    for _, baseComponent, transform in query:
        if name == baseComponent.capturablePointName:
            newMatrix = Matrix(transform.worldTransform)
            newMatrix.translation = transform.worldPosition + Vector3(0, Y_MARKER_OFFSET, 0)
            return newMatrix

    return Matrix()
