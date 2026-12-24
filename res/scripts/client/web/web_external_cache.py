# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/web/web_external_cache.py


class IWebExternalCache(object):

    class IStorage(object):

        def get(self, url):
            raise NotImplementedError
            return
