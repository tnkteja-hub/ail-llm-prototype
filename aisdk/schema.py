from typing import Any, Dict
import jsonschema

def validate_input(schema: Dict[str, Any], data: Dict[str, Any]):
    """Validate using jsonschema semantics (lightweight wrapper)."""
    try:
        jsonschema.validate(instance=data, schema=schema)
        return True, None
    except Exception as e:
        return False, str(e)
