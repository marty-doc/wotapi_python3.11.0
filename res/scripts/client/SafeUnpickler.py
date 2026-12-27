# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/SafeUnpickler.py
from __future__ import absolute_import
import sys, copy
from io import BytesIO
from future.moves import pickle

class SafeUnpickler(object):
    PICKLE_SAFE = {'__builtin__': {
                     0, 1, 2, 3, 4}, 
       'datetime': {
                  'datetime'}, 
       '_BWp': {
              'Array', 'FixedDict'}, 
       'Math': {
              'Vector2', 'Vector3'}}

    def __init__(self):
        import items.components.shared_components as sc
        sc.MechanicsParams.createMechanicsParamsOrigin = copy.deepcopy
        return

    @classmethod
    def find_class(cls, module, name):
        if module not in cls.PICKLE_SAFE:
            raise pickle.UnpicklingError('Attempting to unpickle unsafe module %s' % module)
        __import__(module)
        mod = sys.modules[module]
        classesSet = cls.PICKLE_SAFE[module]
        if name not in classesSet:
            raise pickle.UnpicklingError('Attempting to unpickle unsafe class %s' % name)
        klass = getattr(mod, name)
        return klass

    @classmethod
    def loads(cls, pickle_string):
        pickle_obj = pickle.Unpickler(BytesIO(pickle_string))
        pickle_obj.find_global = cls.find_class
        return pickle_obj.load()
