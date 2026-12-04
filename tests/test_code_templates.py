from utils.code_templates import (
    get_template,
    get_template_names
)


def test_python_templates():
    templates = get_template_names("Python")

    assert "Hello World" in templates
    assert "Factorial" in templates


def test_java_templates():
    templates = get_template_names("Java")

    assert "Hello World" in templates


def test_get_python_template():
    code = get_template("Python", "Factorial")

    assert "factorial" in code


def test_unknown_template():
    code = get_template("Python", "Unknown")

    assert code == ""