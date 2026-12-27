# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/vehicles/mechanics/generic_mechanics/spec_boost_mode/__init__.py
from __future__ import absolute_import
from vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces import ISpecBoostModeMechanicParams, ISpecBoostModeMechanicState
from vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models import SpecBoostModeMechanicParams, SpecBoostModeMechanicState
__all__ = ('ISpecBoostModeMechanicParams', 'ISpecBoostModeMechanicState', 'SpecBoostModeMechanicParams',
           'SpecBoostModeMechanicState', 'DEFAULT_SPEC_BOOST_MODE_PARAMS', 'DEFAULT_SPEC_BOOST_MODE_STATE')
DEFAULT_SPEC_BOOST_MODE_PARAMS = SpecBoostModeMechanicParams(None)
DEFAULT_SPEC_BOOST_MODE_STATE = SpecBoostModeMechanicState(0, 0.0, -1.0)
