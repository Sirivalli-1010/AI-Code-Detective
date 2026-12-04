from modules.static_validator import validate_code

from utils.quality_scorer import calculate_quality_score


def test_valid_python():

    code = """
def add(a, b):
    return a + b
"""

    result = validate_code(
        code,
        "Python"
    )

    assert result["valid"] is True


def test_invalid_python():

    code = """
def add(a, b)
    return a + b
"""

    result = validate_code(
        code,
        "Python"
    )

    assert result["valid"] is False


def test_empty_code():

    result = validate_code(
        "",
        "Python"
    )

    assert result["valid"] is False


def test_quality_score():

    code = """
def add(a, b):
    return a + b
"""

    result = calculate_quality_score(
        code,
        "Python"
    )

    assert 0 <= result["score"] <= 100


def test_quality_grade():

    code = """
def hello():
    print("Hello")
"""

    result = calculate_quality_score(
        code,
        "Python"
    )

    assert result["grade"] in [
        "Excellent",
        "Good",
        "Average",
        "Needs Improvement"
    ]