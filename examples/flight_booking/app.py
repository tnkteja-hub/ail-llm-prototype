from aisdk.registry import CapabilityRegistry
from aisdk.executor import ExecutionBroker
from aisdk.runtime import AILRuntime
from aisdk.workflow import Workflow

# load registry
reg = CapabilityRegistry()
reg.register_from_yaml('examples/flight_booking/ids/search_flights.yaml')

# add booking capability dynamically
reg._caps['book_flight'] = {
    'name': 'book_flight',
    'input_schema': {
        'type': 'object',
        'properties': {
            'flight_id': {'type': 'string'},
            'customer_name': {'type': 'string'}
        },
        'required': ['flight_id', 'customer_name']
    },
    'handler': 'aisdk.adapters.flight_adapter.book_flight'
}

broker = ExecutionBroker()
runtime = AILRuntime(reg, broker)

# simulate search step
wf = Workflow([
    {'capability': 'search_flights', 'params': {'source': 'HYD', 'destination': 'BOM', 'date': '2025-12-25'}},
])

res = wf.run(runtime, {})
print('Search result:', res)

# pick flight and book
book_res = runtime.handle_intent('book_flight', {'flight_id': 'AI101', 'customer_name': 'Test User'})
print('Booking result:', book_res)
--