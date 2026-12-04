import sqlite3
import pytest

from database.db_manager import (
    initialize_database,
    save_analysis,
    get_all_analyses,
    get_analysis_by_id,
    delete_analysis
)


@pytest.fixture(autouse=True)
def setup_database():
    initialize_database()


def sample_result():
    return {
        "summary": "Test analysis",
        "explanation": [],
        "errors": [],
        "corrected_code": "print('Hello')",
        "corrections": [],
        "complexity": {
            "time": "O(1)",
            "space": "O(1)"
        },
        "suggestions": []
    }


def test_save_analysis():
    analysis_id = save_analysis(
        "Python",
        "print('Hello')",
        sample_result()
    )

    assert isinstance(analysis_id, int)
    assert analysis_id > 0


def test_get_all_analyses():
    records = get_all_analyses()

    assert isinstance(records, list)


def test_get_analysis_by_id():
    analysis_id = save_analysis(
        "Python",
        "print('Hello')",
        sample_result()
    )

    result = get_analysis_by_id(analysis_id)

    assert result is not None
    assert result["language"] == "Python"


def test_delete_analysis():
    analysis_id = save_analysis(
        "Python",
        "print('Hello')",
        sample_result()
    )

    delete_analysis(analysis_id)

    result = get_analysis_by_id(analysis_id)

    assert result is None