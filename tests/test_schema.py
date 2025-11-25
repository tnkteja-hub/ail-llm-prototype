from aisdk.schema import validate_input

def test_validate_ok():
    schema = {"type":"object","properties":{"x":{"type":"string"}},"required":["x"]}
    ok, err = validate_input(schema, {"x":"a"})
    assert ok and err is None

def test_validate_fail():
    schema = {"type":"object","properties":{"x":{"type":"string"}},"required":["x"]}
    ok, err = validate_input(schema, {"y":"b"})
    assert not ok
