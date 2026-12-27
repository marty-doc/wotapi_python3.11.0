# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/Lib/distutils/tests/test_versionpredicate.py
import distutils.versionpredicate, doctest
from test.test_support import run_unittest

def test_suite():
    return doctest.DocTestSuite(distutils.versionpredicate)


if __name__ == '__main__':
    run_unittest(test_suite())
