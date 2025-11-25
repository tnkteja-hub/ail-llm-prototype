from typing import Dict, Any
import yaml
import os

class CapabilityRegistry:
    """In-memory registry - load IDS files and expose discovery APIs."""
    def __init__(self):
        self._caps: Dict[str, Dict[str, Any]] = {}

    def register_from_yaml(self, path: str):
        if not os.path.exists(path):
            raise FileNotFoundError(f"IDS file not found: {path}")
        with open(path, "r") as f:
            doc = yaml.safe_load(f)
        name = doc.get("name") or doc.get("capability")
        if not name:
            raise ValueError("Capability YAML must contain a 'name' or 'capability' field")
        self._caps[name] = doc

    def get(self, name: str):
        return self._caps.get(name)

    def list(self):
        return list(self._caps.keys())

    def dump(self):
        return self._caps.copy()
