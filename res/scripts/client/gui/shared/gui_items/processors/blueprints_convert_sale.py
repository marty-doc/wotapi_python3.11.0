# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/shared/gui_items/processors/blueprints_convert_sale.py
from __future__ import absolute_import
import BigWorld
from gui.shared.gui_items.processors import Processor

class ProcessExchangeBlueprintsProcessor(Processor):

    def __init__(self, offerID, count=1):
        super(ProcessExchangeBlueprintsProcessor, self).__init__()
        self.offerID = offerID
        self.count = count
        return

    def _request(self, callback):
        BigWorld.player().exchangeBlueprintsSale(self.offerID, self.count, (lambda code, errStr: self._response(code, callback, errStr=errStr)))
        return
