from typing import Dict

# Mock flight inventory
MOCK_FLIGHTS = [
    {"flight_id": "AI101", "from": "HYD", "to": "BOM", "date": "2025-12-25", "price": 5000},
    {"flight_id": "AI102", "from": "HYD", "to": "BOM", "date": "2025-12-25", "price": 5200},
]

def search_flights(params: Dict):
    src = params.get("source")
    dst = params.get("destination")
    date = params.get("date")
    results = [f for f in MOCK_FLIGHTS if f["from"] == src and f["to"] == dst and f["date"] == date]
    return {"flights": results}

def book_flight(params: Dict):
    flight_id = params.get("flight_id")
    for f in MOCK_FLIGHTS:
        if f["flight_id"] == flight_id:
            return {"booking_id": f"BK-{flight_id}-001", "price": f["price"]}
    raise ValueError("flight not found")
