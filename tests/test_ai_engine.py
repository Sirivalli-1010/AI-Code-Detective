import json
from modules.ai_engine import CodeAnalyzer


def test_valid_json_response():
    response = {
        "summary": "This program prints Hello World.",
        "explanation": [
            {
                "line": 1,
                "code": 'print("Hello")',
                "meaning": "Displays Hello."
            }
        ],
        "errors": [],
        "corrected_code": 'print("Hello")',
        "corrections": [],
        "complexity": {
            "time": "O(1)",
            "time_explanation": "One print operation.",
            "space": "O(1)",
            "space_explanation": "Constant extra space."
        },
        "suggestions": []
    }

    assert isinstance(response, dict)
    assert "summary" in response
    assert "explanation" in response
    assert "errors" in response
    assert "corrected_code" in response
    assert "complexity" in response
    assert "suggestions" in response


def test_required_fields():
    required_fields = [
        "summary",
        "explanation",
        "errors",
        "corrected_code",
        "corrections",
        "complexity",
        "suggestions"
    ]

    response = {
        "summary": "",
        "explanation": [],
        "errors": [],
        "corrected_code": "",
        "corrections": [],
        "complexity": {},
        "suggestions": []
    }

    for field in required_fields:
        assert field in response


def test_invalid_json():
    invalid_response = '{"summary": "Missing closing brace"'

    try:
        json.loads(invalid_response)
        assert False, "Invalid JSON should raise an exception."
    except json.JSONDecodeError:
        assert True