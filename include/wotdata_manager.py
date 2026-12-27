"""Public service interface for WOTDATA operations."""
import logging

from .wotdata_manager_tool import WOTDataTools, LEVELS


class WOTDataManager:
    """Expose storage operations and keep storage ownership in one component."""

    def __init__(self, root, logger=None):
        self.tools = WOTDataTools(root)
        self.logger = logger or logging.getLogger("wotapi.data")

    @property
    def root(self):
        return self.tools.root

    def initialize(self):
        return self.tools.initialize()

    def read_scan_state(self):
        return self.tools.read_scan_state()

    def write_scan_state(self, state):
        return self.tools.write_scan_state(state)

    def health(self):
        return self.tools.health()

    def record_ids(self, level):
        return self.tools.record_ids(level)

    def counts(self):
        return self.tools.counts()

    def stats(self, level=None):
        return self.tools.stats(level)

    def read_page(self, level, shard="records.jsonl", offset=0, limit=100):
        return self.tools.read_page(level, shard, offset, limit)

    def read_page_by_type(self, level, record_type, offset=0, limit=100):
        return self.tools.read_page_by_type(level, record_type, offset, limit)

    def read_page_by_type_cursor(self, level, record_type, cursor=None, limit=100):
        return self.tools.read_page_by_type_cursor(level, record_type, cursor, limit)

    def append_record(self, level, record, shard="records.jsonl"):
        return self.tools.append_record(level, record, shard)

    def append_records(self, level, records, shard="records.jsonl"):
        return self.tools.append_records(level, records, shard)

    def write_document(self, level, document, filename, overwrite=False):
        return self.tools.write_document(level, document, filename, overwrite)

    def read_document(self, level, filename):
        return self.tools.read_document(level, filename)

    def search(self, query, levels=None, fields=None, limit=100,
               case_sensitive=False, exact=False):
        return self.tools.search(query, levels, fields, limit,
                                 case_sensitive, exact)

    def get_record(self, record_id, levels=None):
        return self.tools.get_record(record_id, levels)

    def update_record(self, record_id, updates, levels=None):
        return self.tools.update_record(record_id, updates, levels)

    def delete_record(self, record_id, levels=None, confirm=False):
        return self.tools.delete_record(record_id, levels, confirm)

    def find_related(self, record_id, levels=None):
        return self.tools.find_related(record_id, levels)

    def build_scan_record(self, record_type, qualified_name, level,
                          source=None, data=None, relations=None,
                          status="discovered"):
        return self.tools.build_scan_record(
            record_type, qualified_name, level, source, data, relations, status)

    def build_entity(self, entity_type, qualified_name, level, **kwargs):
        return self.tools.build_entity(entity_type, qualified_name, level, **kwargs)

    def build_evidence(self, entity_id, source, scanner, level, **kwargs):
        return self.tools.build_evidence(entity_id, source, scanner, level, **kwargs)

    def build_relation(self, source_entity_id, target_entity_id,
                       relation_type, level, **kwargs):
        return self.tools.build_relation(
            source_entity_id, target_entity_id, relation_type, level, **kwargs)

    def store_entity(self, record):
        return self.tools.store_entity(record)

    def store_evidence(self, record):
        return self.tools.store_evidence(record)

    def store_relation(self, record):
        return self.tools.store_relation(record)

    def add_relation(self, source_id, target_id, relation, metadata=None, levels=None):
        return self.tools.add_relation(source_id, target_id, relation, metadata, levels)

    def find_by_relation(self, record_id, relation=None, direction="both", levels=None):
        return self.tools.find_by_relation(record_id, relation, direction, levels)

    def upsert_record(self, level, record, shard="records.jsonl", id_field="id"):
        return self.tools.upsert_record(level, record, shard, id_field)

    def find_duplicates(self, levels=None, key_fields=None, limit=1000):
        return self.tools.find_duplicates(levels, key_fields, limit)

    def remove_document(self, level, filename, confirm=False):
        return self.tools.remove_document(level, filename, confirm)

    def validate(self, level=None):
        return self.tools.validate(level)

    def rebuild_indexes(self, level=None):
        return self.tools.rebuild_indexes(level)

    def export_jsonl(self, destination, levels=None):
        return self.tools.export_jsonl(destination, levels)

    def import_jsonl(self, source, level, shard="records.jsonl"):
        return self.tools.import_jsonl(source, level, shard)

    def group_counts(self, level):
        return self.tools.group_counts(level)

    def close(self):
        return self.tools.close()
