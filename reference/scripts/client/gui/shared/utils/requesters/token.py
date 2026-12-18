# Embedded file name: scripts/client/gui/shared/utils/requesters/token.py
from __future__ import absolute_import
from collections import namedtuple
Token = namedtuple('Token', ('expireTime', 'count'))