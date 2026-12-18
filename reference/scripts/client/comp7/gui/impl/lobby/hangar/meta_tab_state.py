# Embedded file name: comp7/scripts/client/comp7/gui/impl/lobby/hangar/meta_tab_state.py
from __future__ import absolute_import

class IMetaTabState(object):

    @property
    def tabId(self):
        raise NotImplementedError