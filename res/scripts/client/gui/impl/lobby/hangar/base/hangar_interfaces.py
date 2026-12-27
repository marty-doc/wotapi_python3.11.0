# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/hangar/base/hangar_interfaces.py
from __future__ import absolute_import
import typing
from gui.shared.utils.requesters import RequestCriteria
if typing.TYPE_CHECKING:
    from Event import Event
    from gui.shared.gui_items import Vehicle

class IVehicleFilter(object):
    onDiff = None

    @property
    def criteria(self):
        raise NotImplementedError
        return

    @property
    def vehicles(self):
        raise NotImplementedError
        return

    def initialize(self):
        raise NotImplementedError
        return

    def destroy(self):
        raise NotImplementedError
        return


class IAccountStyles(object):
    onChanged = None

    @property
    def criteria(self):
        raise NotImplementedError
        return

    def initialize(self):
        raise NotImplementedError
        return

    def destroy(self):
        raise NotImplementedError
        return
