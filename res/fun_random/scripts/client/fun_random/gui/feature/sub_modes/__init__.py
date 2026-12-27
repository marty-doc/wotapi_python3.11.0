# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: fun_random/scripts/client/fun_random/gui/feature/sub_modes/__init__.py
from __future__ import absolute_import
import typing
from fun_random_common.fun_constants import FunSubModeImpl
from fun_random.gui.feature.sub_modes.base_sub_mode import FunBaseSubMode
from fun_random.gui.feature.sub_modes.dev_sub_mode import FunDevSubMode
from fun_random.gui.shared.fun_system_factory import registerFunRandomSubMode, collectFunRandomSubMode
if typing.TYPE_CHECKING:
    from fun_random.gui.feature.sub_modes.base_sub_mode import IFunSubMode
    from fun_random.helpers.server_settings import FunSubModeConfig

def registerFunRandomSubModes():
    registerFunRandomSubMode(FunSubModeImpl.DEV_TEST, FunDevSubMode)
    return


def createFunSubMode(subModeSettings):
    return (collectFunRandomSubMode(subModeSettings.client.subModeImpl) or FunBaseSubMode)(subModeSettings)
