# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/cgf_state_machine/transitions_base.py
from __future__ import absolute_import
import abc, logging
from py2to3.patched_future import with_metaclass

class TransitionBase(with_metaclass(abc.ABCMeta, object)):
    _DEV_ONLY = False
    _logger = logging.getLogger('CGFStateMachine')

    @classmethod
    def isDevOnly(cls):
        return cls._DEV_ONLY

    @classmethod
    def transitionTypeName(cls):
        return cls.__name__

    @classmethod
    def transitionDisplayName(cls):
        return cls.__name__

    def activate(self, gameObject):
        return

    def deactivate(self):
        return

    @abc.abstractmethod
    def update(self):
        return False
