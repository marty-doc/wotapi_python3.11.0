# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/meta/ManualChapterViewMeta.py
from gui.Scaleform.framework.entities.View import View

class ManualChapterViewMeta(View):

    def closeView(self):
        self._printOverrideError('closeView')
        return

    def pageButtonClicked(self, pageType):
        self._printOverrideError('pageButtonClicked')
        return

    def buttonHighlighted(self):
        self._printOverrideError('buttonHighlighted')
        return

    def onPreviewClicked(self, videoUrl):
        self._printOverrideError('onPreviewClicked')
        return

    def onPageChanged(self, id):
        self._printOverrideError('onPageChanged')
        return

    def as_setInitDataS(self, data):
        if self._isDAAPIInited():
            return self.flashObject.as_setInitData(data)
        return

    def as_setPagesS(self, pages):
        if self._isDAAPIInited():
            return self.flashObject.as_setPages(pages)
        return

    def as_showPageS(self, index):
        if self._isDAAPIInited():
            return self.flashObject.as_showPage(index)
        return
