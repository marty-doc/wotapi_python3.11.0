# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: holiday_ops/scripts/common/holiday_ops_common/exception.py
from __future__ import absolute_import
from holiday_ops_common.ho_constants import YEARS_INFO
from soft_exception import SoftException

class HOSoftException(SoftException):

    def __init__(self, msg, *args):
        super(HOSoftException, self).__init__()
        self.msg = msg
        self.args = args
        return

    def __str__(self):
        return ('HO{}: {} {}').format(YEARS_INFO.CURRENT_YEAR, self.msg, self.args)
