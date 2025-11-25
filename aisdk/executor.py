from typing import Any, Dict
import importlib
import time

class ExecutionBroker:
    def __init__(self):
        self.log = []

    def execute(self, handler_path: str, params: Dict[str, Any]) -> Dict[str, Any]:
        # naive dotted import
        try:
            module_name, func_name = handler_path.rsplit(".", 1)
            module = importlib.import_module(module_name)
            func = getattr(module, func_name)
        except Exception as e:
            return {"status": "error", "error": f"handler import error: {e}"}
        start = time.time()
        try:
            res = func(params)
            duration = time.time() - start
            entry = {"handler": handler_path, "params": params, "result": res, "dur": duration}
            self.log.append(entry)
            return {"status": "success", "data": res}
        except Exception as e:
            return {"status": "error", "error": str(e)}
