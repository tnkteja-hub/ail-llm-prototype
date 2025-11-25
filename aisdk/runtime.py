from .registry import CapabilityRegistry
from .schema import validate_input
from .executor import ExecutionBroker

class AILRuntime:
    def __init__(self, registry: CapabilityRegistry, broker: ExecutionBroker):
        self.registry = registry
        self.broker = broker

    def handle_intent(self, capability_name: str, params: dict):
        cap = self.registry.get(capability_name)
        if not cap:
            return {"status": "error", "error": "unknown capability"}
        schema = cap.get("input_schema") or cap.get("params")
        if schema:
            ok, err = validate_input(schema, params)
            if not ok:
                return {"status": "error", "error": f"validation failed: {err}"}
        handler = cap.get("handler")
        if not handler:
            return {"status": "error", "error": "no handler configured for capability"}
        return self.broker.execute(handler, params)
