from modules.static_validator import validate_code


def test_valid_python():
    result = validate_code(
        "print('Hello World')",
        "Python"
    )

    assert result["valid"] is True


def test_invalid_python():
    result = validate_code(
        "print('Hello'",
        "Python"
    )

    assert result["valid"] is False


def test_empty_python():
    result = validate_code(
        "",
        "Python"
    )

    assert result["valid"] is True


def test_valid_python_function():
    code = """
def add(a, b):
    return a + b
"""

    result = validate_code(code, "Python")

    assert result["valid"] is True