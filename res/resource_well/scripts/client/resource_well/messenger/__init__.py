# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: resource_well/scripts/client/resource_well/messenger/__init__.py
from __future__ import absolute_import
from chat_shared import SYS_MESSAGE_TYPE as _SM_TYPE
from gui.shared.system_factory import registerMessengerServerFormatter
from resource_well.messenger.formatters.service_channel import ResourceWellRewardFormatter, ResourceWellNoVehiclesFormatter

def registerResourceWellMessengerFormatter():
    registerMessengerServerFormatter(_SM_TYPE.resourceWellReward.index(), ResourceWellRewardFormatter())
    registerMessengerServerFormatter(_SM_TYPE.resourceWellNoVehicles.index(), ResourceWellNoVehiclesFormatter())
    return
