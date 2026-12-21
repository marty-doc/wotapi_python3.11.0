"""Sequential coordinator for validated REPL research levels."""

from .wotscaner_manager_tool import REPLTools
from .wotdata_manager_tool import LEVELS


class WoTScannerManager:
    """Coordinate one-at-a-time REPL operations and level progression."""

    def __init__(self, data_manager, repl_tools=None, logger=None):
        self.data = data_manager
        self.repl = repl_tools or REPLTools()
        self.logger = logger
        self.level_index = 0

    def set_transport(self, transport):
        """Attach or detach the TCP transport."""
        self.repl.attach(transport)

    def capture_loaded_modules(self):
        """Request the loaded-module inventory from the game REPL."""
        return self.repl.execute(self.repl.loaded_modules_probe())

    def import_one(self, module_name):
        """Import exactly one requested module through the game REPL."""
        return self.repl.execute(self.repl.import_probe(module_name))

    def active_level(self):
        """Return the next level awaiting research, if any."""
        if self.level_index >= len(LEVELS):
            return None
        return LEVELS[self.level_index]

    def complete_level(self, level, validated):
        """Advance only when the active level has been validated."""
        if level != self.active_level() or not validated:
            raise RuntimeError(
                "Level must be validated and completed in order"
            )

        self.level_index += 1
        return self.active_level()
