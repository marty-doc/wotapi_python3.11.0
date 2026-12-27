# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/tutorial/__init__.py
from __future__ import absolute_import
from skeletons.tutorial import ITutorialLoader

def getTutorialConfig(manager):
    from tutorial.loader import TutorialLoader
    loader = TutorialLoader()
    loader.init()
    manager.addInstance(ITutorialLoader, loader, finalizer='fini')
    return
