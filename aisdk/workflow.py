from typing import List, Dict

class Workflow:
    def __init__(self, steps: List[Dict]):
        self.steps = steps

    def run(self, runtime, context: Dict):
        # naive sequential runner
        for step in self.steps:
            cap = step["capability"]
            # if step.params maps keys to context keys or literals
            params = {}
            for k, v in step.get("params", {}).items():
                if isinstance(v, str) and v.startswith("$"):
                    # lookup from context variable (e.g., "$user_email")
                    params[k] = context.get(v[1:], None)
                else:
                    params[k] = v
            res = runtime.handle_intent(cap, params)
            if res.get("status") != "success":
                return res
            # merge result data into context
            context.update(res.get("data") or {})
        return {"status": "success", "context": context}
