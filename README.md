# AIL-LLM Prototype


Reference prototype for the Application Interface Layer for LLMs (AIL-LLM).


## Quickstart


1. Create virtualenv: `python -m venv .venv && source .venv/bin/activate`
2. Install: `pip install -r requirements.txt`
3. Run example: `python examples/flight_booking/app.py`


## Structure
- `aisdk/` : core runtime, registry, schema validation, executor
- `examples/flight_booking` : sample IDS and app demonstrating a mock flight booking flow
- `tests/` : unit tests


## Goals
- Demonstrate capability registry + IDS
- Show LLM → structured intent → validated execution cycle