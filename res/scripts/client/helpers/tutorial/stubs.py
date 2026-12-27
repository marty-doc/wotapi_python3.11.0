# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/helpers/tutorial/stubs.py
from __future__ import absolute_import
from skeletons.tutorial import ITutorialLoader, IGuiController

class StubGuiController(IGuiController):

    def getViewTutorialID(self, _):
        return

    def init(self, guiProviders):
        return

    def setup(self, isEnabled=False, path=''):
        return

    def fini(self):
        return

    def setHintsWithClientTriggers(self, clientTriggers):
        return

    def getFoundComponentsIDs(self):
        return []

    def setCriteria(self, name, value):
        return

    def setViewCriteria(self, componentID, viewUniqueName):
        return

    def setTriggers(self, componentID, triggers):
        return

    def clearTriggers(self, componentID):
        return

    def showInteractiveHint(self, componentID, content, triggers=None, silent=False):
        return

    def closeInteractiveHint(self, componentID):
        return

    def setComponentProps(self, componentID, props):
        return

    def playComponentAnimation(self, componentID, animType):
        return

    def stopComponentAnimation(self, componentID, animType):
        return

    def setupViewContextHints(self, viewTutorialID, hintsData, hintsArgs=None):
        return

    def clear(self):
        return


class StubTutorialLoader(ITutorialLoader):

    def __init__(self):
        super(StubTutorialLoader, self).__init__()
        self.__gui = StubGuiController()
        return

    @property
    def gui(self):
        return self.__gui

    @property
    def tutorial(self):
        return

    @property
    def hintsManager(self):
        return

    @property
    def tutorialID(self):
        return ''

    @property
    def isRunning(self):
        return False

    def isTutorialStopped(self):
        return False

    def init(self):
        return

    def fini(self):
        return

    def run(self, settingsID, state=None):
        return

    def stop(self, restore=True):
        return

    def refuse(self):
        return
