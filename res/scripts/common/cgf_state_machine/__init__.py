# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/cgf_state_machine/__init__.py
from __future__ import absolute_import
from . import actions, transitions
from .registrar import StateActionsRegistrar, TransitionsRegistrar
g_actionsRegistrar = StateActionsRegistrar()
g_actionsRegistrar.regActionsFromModule(actions)
g_transitionsRegistrar = TransitionsRegistrar()
g_transitionsRegistrar.regTransitionsFromModule(transitions)
