# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/Scaleform/daapi/view/common/report_bug.py
from __future__ import absolute_import
from adisp import adisp_process
from gui import GUI_SETTINGS, DialogsInterface, makeHtmlString
from gui.Scaleform.daapi.view.dialogs import DIALOG_BUTTON_ID
from gui.Scaleform.daapi.view.meta.ReportBugPanelMeta import ReportBugPanelMeta
from gui.impl import backport
from gui.impl.gen import R
from helpers import dependency
from skeletons.gui.game_control import IExternalLinksController

class ReportBugPanel(ReportBugPanelMeta):

    def reportBug(self):
        self.reportBugOpenConfirm()
        return

    def _populate(self):
        super(ReportBugPanel, self)._populate()
        if GUI_SETTINGS.reportBugLink:
            text = backport.text(R.strings.menu.ingame_menu.links.report_bug())
            reportBugLink = self.makeHyperLink('ingameMenu', text)
            self.as_setHyperLinkS(reportBugLink)
        return

    @staticmethod
    def makeHyperLink(linkType, text):
        ctx = {'linkType': linkType, 
           'text': text}
        linkHtml = makeHtmlString('html_templates:lobby/system_messages', 'link', ctx)
        return linkHtml

    @staticmethod
    @adisp_process
    def reportBugOpenConfirm():
        isOk = yield DialogsInterface.showI18nConfirmDialog('reportBug', focusedID=DIALOG_BUTTON_ID.SUBMIT)
        if isOk:
            links = dependency.instance(IExternalLinksController)
            links.open(GUI_SETTINGS.reportBugLink)
        return
