# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/helpers/laser_sight_matrix_provider.py
from __future__ import absolute_import
import Math

class LaserSightMatrixProvider(object):
    __slots__ = ('__beamLength', '__beamMatrix')

    def __init__(self):
        super(LaserSightMatrixProvider, self).__init__()
        self.__beamLength = 0.0
        self.__beamMatrix = Math.MatrixProduct()
        self.__beamMatrix.a = Math.Matrix()
        self.__beamMatrix.b = Math.Matrix()
        return

    @property
    def beamMatrix(self):
        return self.__beamMatrix

    @beamMatrix.setter
    def beamMatrix(self, matrix):
        self.__beamMatrix.a.setScale((1.0, 1.0, self.__beamLength))
        self.__beamMatrix.b = matrix
        return

    @property
    def beamLength(self):
        return self.__beamLength

    @beamLength.setter
    def beamLength(self, length):
        self.__beamLength = length
        self.__beamMatrix.a.setScale((1.0, 1.0, self.__beamLength))
        return
