# uncompyle6 version 3.9.3
# Python bytecode version base 2.7 (62211)
# Decompiled from: Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)]
# Embedded file name: scripts/common/Lib/xml/sax/handler.py
version = '2.0beta'

class ErrorHandler:

    def error(self, exception):
        raise exception
        return

    def fatalError(self, exception):
        raise exception
        return

    def warning(self, exception):
        print exception
        return


class ContentHandler:

    def __init__(self):
        self._locator = None
        return

    def setDocumentLocator(self, locator):
        self._locator = locator
        return

    def startDocument(self):
        return

    def endDocument(self):
        return

    def startPrefixMapping(self, prefix, uri):
        return

    def endPrefixMapping(self, prefix):
        return

    def startElement(self, name, attrs):
        return

    def endElement(self, name):
        return

    def startElementNS(self, name, qname, attrs):
        return

    def endElementNS(self, name, qname):
        return

    def characters(self, content):
        return

    def ignorableWhitespace(self, whitespace):
        return

    def processingInstruction(self, target, data):
        return

    def skippedEntity(self, name):
        return


class DTDHandler:

    def notationDecl(self, name, publicId, systemId):
        return

    def unparsedEntityDecl(self, name, publicId, systemId, ndata):
        return


class EntityResolver:

    def resolveEntity(self, publicId, systemId):
        return systemId


feature_namespaces = 'http://xml.org/sax/features/namespaces'
feature_namespace_prefixes = 'http://xml.org/sax/features/namespace-prefixes'
feature_string_interning = 'http://xml.org/sax/features/string-interning'
feature_validation = 'http://xml.org/sax/features/validation'
feature_external_ges = 'http://xml.org/sax/features/external-general-entities'
feature_external_pes = 'http://xml.org/sax/features/external-parameter-entities'
all_features = [
 feature_namespaces, 
 feature_namespace_prefixes, 
 feature_string_interning, 
 feature_validation, 
 feature_external_ges, 
 feature_external_pes]
property_lexical_handler = 'http://xml.org/sax/properties/lexical-handler'
property_declaration_handler = 'http://xml.org/sax/properties/declaration-handler'
property_dom_node = 'http://xml.org/sax/properties/dom-node'
property_xml_string = 'http://xml.org/sax/properties/xml-string'
property_encoding = 'http://www.python.org/sax/properties/encoding'
property_interning_dict = 'http://www.python.org/sax/properties/interning-dict'
all_properties = [
 property_lexical_handler, 
 property_dom_node, 
 property_declaration_handler, 
 property_xml_string, 
 property_encoding, 
 property_interning_dict]
