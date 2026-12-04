from utils.quality_scorer import calculate_quality_score


def test_quality_score_range():
    code = """
def add(a, b):
    return a + b
"""

    result = calculate_quality_score(code, "Python")

    assert 0 <= result["score"] <= 100


def test_quality_grade():
    code = "print('Hello World')"

    result = calculate_quality_score(code, "Python")

    assert result["grade"] in [
        "Excellent",
        "Good",
        "Average",
        "Needs Improvement"
    ]


def test_empty_code():
    result = calculate_quality_score("", "Python")

    assert 0 <= result["score"] <= 100