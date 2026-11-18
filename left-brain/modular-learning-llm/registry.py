"""Registry + Orchestrator: how modules stay isolated yet compose.

Isolation: each module owns its store file and its domain logic. Modules
never call each other directly.

Composition: the Orchestrator is the only shared surface. It routes each
ingested event to every module that accepts it, runs learning across all
modules, and fans recall queries out to all of them, tagging results by
module name. Cross-module insight happens in the orchestrator (or in a
future composer module), never by modules reaching into each other's
stores.
"""

from module_base import BaseModule  # noqa: F401  (re-exported for convenience)


class Registry:
    """Holds modules by name and routes events to the ones that accept them."""

    def __init__(self):
        self.modules = {}

    def register(self, module):
        if module.name in self.modules:
            raise ValueError("module %r is already registered" % module.name)
        self.modules[module.name] = module
        return module

    def route(self, event):
        """Deliver one event to every accepting module. Returns module names."""
        delivered = []
        for module in self.modules.values():
            if module.observe(event):
                delivered.append(module.name)
        return delivered


class Orchestrator:
    """Single entry point: ingest -> learn -> recall, across all modules."""

    def __init__(self, registry=None):
        self.registry = registry or Registry()

    def register(self, module):
        return self.registry.register(module)

    def ingest(self, event):
        """Route one observation event to accepting modules."""
        if not isinstance(event, dict):
            raise TypeError("event must be a dict")
        return self.registry.route(event)

    def learn_all(self):
        """Run learn() on every module. Returns {module_name: new_entries}."""
        return {
            name: module.learn() for name, module in self.registry.modules.items()
        }

    def recall_all(self, query):
        """Fan a recall query out to every module. Returns {name: hits}."""
        return {
            name: module.recall(query) for name, module in self.registry.modules.items()
        }

    def status_all(self):
        return {
            name: module.status() for name, module in self.registry.modules.items()
        }
