import ast


def calculate_quality_score(code, language):

    score = 100

    issues = []

    lines = code.splitlines()

    # Check empty code lines

    if not code.strip():

        return {
            "score": 0,
            "grade": "N/A",
            "issues": ["Code is empty."]
        }

    # Long lines

    long_lines = [
        index + 1
        for index, line in enumerate(lines)
        if len(line) > 100
    ]

    if long_lines:

        score -= min(
            len(long_lines) * 2,
            15
        )

        issues.append(
            f"{len(long_lines)} lines exceed 100 characters."
        )

    # Excessive code length

    if len(lines) > 300:

        score -= 10

        issues.append(
            "Program contains more than 300 lines."
        )

    # Python-specific checks

    if language == "Python":

        try:

            tree = ast.parse(code)

            function_count = sum(
                isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
                for node in ast.walk(tree)
            )

            if function_count == 0:

                issues.append(
                    "Consider organizing reusable logic into functions."
                )

            # Detect unused imports approximately

            imports = []

            for node in ast.walk(tree):

                if isinstance(node, ast.Import):

                    for alias in node.names:

                        imports.append(
                            alias.asname or alias.name.split(".")[0]
                        )

                elif isinstance(node, ast.ImportFrom):

                    for alias in node.names:

                        imports.append(
                            alias.asname or alias.name
                        )

            for name in imports:

                used = any(
                    isinstance(node, ast.Name)
                    and node.id == name
                    and isinstance(node.ctx, ast.Load)
                    for node in ast.walk(tree)
                )

                if not used:

                    score -= 3

                    issues.append(
                        f"Possible unused import: {name}"
                    )

        except SyntaxError:

            score -= 20

            issues.append(
                "Syntax errors prevent complete quality analysis."
            )

    score = max(0, min(score, 100))

    if score >= 90:

        grade = "Excellent"

    elif score >= 75:

        grade = "Good"

    elif score >= 60:

        grade = "Average"

    else:

        grade = "Needs Improvement"

    return {
        "score": score,
        "grade": grade,
        "issues": issues
    }