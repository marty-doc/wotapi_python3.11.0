# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/client/messenger/proto/xmpp/extensions/blocking_cmd.py
from __future__ import absolute_import
from messenger.proto.xmpp.extensions import PyExtension, PyQuery
from messenger.proto.xmpp.extensions.contact_item import ContactItemExtension
from messenger.proto.xmpp.extensions.ext_constants import XML_NAME_SPACE as _NS
from messenger.proto.xmpp.extensions.ext_constants import XML_TAG_NAME as _TAG
from messenger.proto.xmpp.extensions.shared_handlers import IQChildHandler
from messenger.proto.xmpp.gloox_constants import IQ_TYPE

def _createBlockListExt():
    return PyExtension(_TAG.BLOCK_LIST).setXmlNs(_NS.BLOCKING_CMD)


def _createBlockItemExt(jid=None):
    return PyExtension(_TAG.BLOCK_ITEM).setXmlNs(_NS.BLOCKING_CMD).setChild(ContactItemExtension(jid))


def _createUnblockItemExt(jid=None):
    return PyExtension(_TAG.UNBLOCK_ITEM).setXmlNs(_NS.BLOCKING_CMD).setChild(ContactItemExtension(jid))


class BlockListQuery(PyQuery):

    def __init__(self):
        super(BlockListQuery, self).__init__(IQ_TYPE.GET, _createBlockListExt())
        return


class BlockListHandler(IQChildHandler):

    def __init__(self):
        super(BlockListHandler, self).__init__(_createBlockListExt().setChild(ContactItemExtension()))
        return


class BlockItemQuery(PyQuery):

    def __init__(self, jid):
        super(BlockItemQuery, self).__init__(IQ_TYPE.SET, _createBlockItemExt(jid))
        return


class BlockItemHandler(IQChildHandler):

    def __init__(self):
        super(BlockItemHandler, self).__init__(_createBlockItemExt())
        return


class UnblockItemQuery(PyQuery):

    def __init__(self, jid):
        super(UnblockItemQuery, self).__init__(IQ_TYPE.SET, _createUnblockItemExt(jid))
        return


class UnblockItemHandler(IQChildHandler):

    def __init__(self):
        super(UnblockItemHandler, self).__init__(_createUnblockItemExt())
        return
