# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/gui/platform/base/settings.py
import httplib
REQUEST_TIMEOUT = 30.0
POLLING_PERIOD = 1.0
POLLING_REQUEST_TIMEOUT = 15.0
SOLVE_POW_TIMEOUT = 15.0
CONTENT_WAITING = 'loadContent'
ACCEPTED_HTTP_CODES = (
 httplib.OK, httplib.CREATED)
