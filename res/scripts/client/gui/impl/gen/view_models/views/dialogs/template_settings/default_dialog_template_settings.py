# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/dialogs/template_settings/default_dialog_template_settings.py
from enum import Enum
from frameworks.wulf import ViewModel

class DisplayFlags(Enum):
    RESPONSIVEHEADER = 'responsiveHeader'
    RESPONSIVECLOSEPOSITION = 'responsiveClosePosition'
    DISABLERESPONSIVECONTENTPOSITION = 'disableResponsiveContentPosition'


class DefaultDialogTemplateSettings(ViewModel):
    __slots__ = ()

    def __init__(self, properties=0, commands=0):
        super(DefaultDialogTemplateSettings, self).__init__(properties=properties, commands=commands)
        return

    def _initialize(self):
        super(DefaultDialogTemplateSettings, self)._initialize()
        return
