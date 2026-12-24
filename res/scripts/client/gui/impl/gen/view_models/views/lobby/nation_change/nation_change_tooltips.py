# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/gen/view_models/views/lobby/nation_change/nation_change_tooltips.py
from frameworks.wulf import ViewModel

class NationChangeTooltips(ViewModel):
    __slots__ = ()
    TOOLTIP_NC_VEHICLE = 'carouselVehicle'
    TOOLTIP_NC_TANKMAN = 'tankman'
    TOOLTIP_NC_HANGARMODULE = 'nationChangeHangarModule'
    TOOLTIP_NC_HANGARSHELL = 'nationChangeHangarShell'
    TOOLTIP_NC_BATTLEBOOSTER = 'nationChangeBattleBooster'

    def __init__(self, properties=0, commands=0):
        super(NationChangeTooltips, self).__init__(properties=properties, commands=commands)
        return

    def _initialize(self):
        super(NationChangeTooltips, self)._initialize()
        return
