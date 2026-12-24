# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/hangar/base/vehicle_playlists_helper.py
from __future__ import absolute_import
import typing

class IVehiclePlaylistsGuiHelper(object):

    @classmethod
    def isPlaylistsSupported(cls):
        raise NotImplementedError
        return


class EmptyVehiclePlaylistsGuiHelper(IVehiclePlaylistsGuiHelper):

    @classmethod
    def isPlaylistsSupported(cls):
        return


class DefaultVehiclePlaylistsGuiHelper(IVehiclePlaylistsGuiHelper):

    @classmethod
    def isPlaylistsSupported(cls):
        return False


class RandomVehiclePlaylistsGuiHelper(IVehiclePlaylistsGuiHelper):

    @classmethod
    def isPlaylistsSupported(cls):
        return True
