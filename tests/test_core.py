import jsonschema
import json
from src.run_query import run_query


def test_valid_json():
    result = run_query("What is Python?")
    schema = {
        "type": "object",
        "properties": {
            "answer": {"type": "string"},
            "confidence": {"type": "number"},
            "actions": {"type": "array"},
        },
        "required": ["answer", "confidence", "actions"]
    }
    jsonschema.validate(result, schema)
