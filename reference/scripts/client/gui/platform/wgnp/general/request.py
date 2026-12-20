# Embedded file name: scripts/client/gui/platform/wgnp/general/request.py
from gui.platform.base.request import Params

class AccountCountryParams(Params):
    url = './personal/api/v2/realm/'
    method = 'GET'