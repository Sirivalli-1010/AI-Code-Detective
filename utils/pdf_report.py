import io

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Preformatted,
    Table,
    TableStyle
)


def generate_pdf_report(
    language,
    original_code,
    result,
    quality,
    validation
):

    buffer = io.BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph(
            "AI CODE DETECTIVE",
            styles["Title"]
        )
    )

    story.append(
        Paragraph(
            "AI-Powered Code Analysis Report",
            styles["Heading2"]
        )
    )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            f"<b>Programming Language:</b> {language}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Quality Score:</b> {quality['score']}/100 "
            f"({quality['grade']})",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Syntax Validation:</b> "
            f"{validation['message']}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            "Program Summary",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            result.get("summary", "Not available"),
            styles["BodyText"]
        )
    )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            "Original Source Code",
            styles["Heading2"]
        )
    )

    story.append(
        Preformatted(
            original_code[:12000],
            styles["Code"]
        )
    )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            "Corrected Source Code",
            styles["Heading2"]
        )
    )

    corrected = result.get("corrected_code", "")

    story.append(
        Preformatted(
            corrected[:12000],
            styles["Code"]
        )
    )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            "Complexity Analysis",
            styles["Heading2"]
        )
    )

    complexity = result.get("complexity", {})

    data = [
        ["Metric", "Analysis"],
        [
            "Time Complexity",
            complexity.get("time", "Unknown")
        ],
        [
            "Space Complexity",
            complexity.get("space", "Unknown")
        ]
    ]

    table = Table(
        data,
        colWidths=[2 * inch, 4 * inch]
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#26354D")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 8)
        ])
    )

    story.append(table)

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            "Detected Errors",
            styles["Heading2"]
        )
    )

    errors = result.get("errors", [])

    if errors:

        for error in errors:

            story.append(
                Paragraph(
                    f"<b>{error.get('type', 'Issue')}</b>: "
                    f"{error.get('description', '')}",
                    styles["BodyText"]
                )
            )

            story.append(Spacer(1, 5))

    else:

        story.append(
            Paragraph(
                "No issues identified by AI analysis.",
                styles["BodyText"]
            )
        )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            "Optimization Suggestions",
            styles["Heading2"]
        )
    )

    for suggestion in result.get("suggestions", []):

        story.append(
            Paragraph(
                f"• {suggestion}",
                styles["BodyText"]
            )
        )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "<i>Disclaimer: AI-generated analysis may contain "
            "inaccuracies. Compiler validation only checks "
            "compilation and does not prove runtime correctness. "
            "Quality scores are heuristic estimates.</i>",
            styles["Italic"]
        )
    )

    document.build(story)

    buffer.seek(0)

    return buffer.getvalue()