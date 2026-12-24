# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/impl/lobby/vehicle_hub/vehicle_hub_wallet_presenter.py
from __future__ import absolute_import
from gui.impl.lobby.page.wallet_presenter import WalletPresenter, GoldProvider, CreditsProvider, CrystalProvider, FreeXpProvider

class VehicleHubWalletPresenter(WalletPresenter):

    def __init__(self):
        super(VehicleHubWalletPresenter, self).__init__((
         CrystalProvider(),
         GoldProvider(),
         CreditsProvider(),
         FreeXpProvider()))
        return
