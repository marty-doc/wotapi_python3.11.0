"""Public interface for the WOTDATA storage manager."""

from .wotdata_manager_tool import WOTDataTools


class WOTDataManager:
    """Expose the supported WOTDATA operations to the application."""

    def __init__(self, root, logger=None):
        self.tools = WOTDataTools(root)
        self.logger = logger

    def initialize(self):
        return self.tools.initialize()

    def counts(self):
        return self.tools.counts()

    def read_page(
        self, level, shard="records.jsonl", offset=0, limit=100
    ):
        return self.tools.read_page(level, shard, offset, limit)

    def append_record(self, level, record, shard="records.jsonl"):
        return self.tools.append_record(level, record, shard)

    def write_document(self, level, document, filename):
        return self.tools.write_document(level, document, filename)

    def group_counts(self, level):
        return self.tools.group_counts(level)

    def read_page_by_type(
        self, level, record_type, offset=0, limit=100
    ):
        return self.tools.read_page_by_type(
            level, record_type, offset, limit
        )

    def read_page_by_type_cursor(
        self, level, record_type, cursor=None, limit=100
    ):
        return self.tools.read_page_by_type_cursor(
            level, record_type, cursor, limit
        )
