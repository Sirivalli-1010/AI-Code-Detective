import ast
import shutil
import subprocess
import tempfile

from pathlib import Path



def validate_python(code):

    # Empty code is syntactically valid Python.
    if not code or not code.strip():
        return {
            "valid": True,
            "type": "Python",
            "message": "No code provided to validate.",
            "line": None
        }

    try:
        ast.parse(code)

        return {
            "valid": True,
            "type": "Python",
            "message": "Python syntax is valid.",
            "line": None
        }

    except SyntaxError as error:
        return {
            "valid": False,
            "type": "Python",
            "message": error.msg,
            "line": error.lineno
        }


def validate_compiled_language(code, language):

    compiler_config = {

        "C": {
            "compiler": "gcc",
            "filename": "main.c",
            "arguments": ["-fsyntax-only"]
        },

        "C++": {
            "compiler": "g++",
            "filename": "main.cpp",
            "arguments": ["-fsyntax-only"]
        },

        "Java": {
            "compiler": "javac",
            "filename": "Main.java",
            "arguments": ["-proc:none"]
        }

    }

    config = compiler_config.get(language)

    if not config:

        return {
            "valid": None,
            "type": "Compiler",
            "message": "Compiler validation is not configured.",
            "line": None
        }

    compiler = shutil.which(config["compiler"])

    if not compiler:

        return {
            "valid": None,
            "type": "Compiler",
            "message": (
                f"{config['compiler']} is not installed "
                "or is not available in PATH."
            ),
            "line": None
        }

    try:

        with tempfile.TemporaryDirectory() as temp_dir:

            source_path = Path(temp_dir) / config["filename"]

            source_path.write_text(
                code,
                encoding="utf-8"
            )

            command = [
                compiler,
                *config["arguments"],
                str(source_path)
            ]

            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=10,
                cwd=temp_dir
            )

            if result.returncode == 0:

                return {
                    "valid": True,
                    "type": "Compiler",
                    "message": "Compilation checks passed.",
                    "line": None
                }

            return {
                "valid": False,
                "type": "Compiler",
                "message": (
                    result.stderr[:5000]
                    or result.stdout[:5000]
                    or "Compiler reported an error."
                ),
                "line": None
            }

    except subprocess.TimeoutExpired:

        return {
            "valid": None,
            "type": "Compiler",
            "message": "Compiler validation timed out.",
            "line": None
        }

    except OSError as error:

        return {
            "valid": None,
            "type": "Compiler",
            "message": str(error),
            "line": None
        }

def validate_code(code, language):

    # Python empty code is syntactically valid.
    if language == "Python":
        return validate_python(code)

    # Empty input for other languages is rejected.
    if not code or not code.strip():
        return {
            "valid": False,
            "type": "Input",
            "message": "Code cannot be empty.",
            "line": None
        }

    if language in ["C", "C++", "Java"]:
        return validate_compiled_language(code, language)

    return {
        "valid": None,
        "type": "Syntax",
        "message": (
            "No local syntax validator is configured "
            "for this language."
        ),
        "line": None
    }
