import json
import streamlit as st

from components.comparison import render_comparison


def render_results(
    result,
    original_code=None,
    quality=None,
    validation=None
):

    st.divider()

    st.header("📊 Code Analysis Report")

    st.success(result["summary"])

    # Quality score

    if quality:

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Code Quality Score",
                f"{quality['score']}/100"
            )

        with col2:

            st.metric(
                "Quality Grade",
                quality["grade"]
            )

        with st.expander("View Quality Assessment"):

            for issue in quality["issues"]:

                st.warning(issue)

            if not quality["issues"]:

                st.success(
                    "No issues found by the configured quality checks."
                )

    # Validation

    if validation:

        st.markdown("### 🔎 Syntax / Compiler Validation")

        if validation["valid"] is True:

            st.success(validation["message"])

        elif validation["valid"] is False:

            st.error(validation["message"])

        else:

            st.info(validation["message"])

    tabs = st.tabs([
        "Explanation",
        "Errors",
        "Corrected Code",
        "Comparison",
        "Complexity",
        "Suggestions"
    ])

    with tabs[0]:

        st.subheader("Line-by-Line Explanation")

        for item in result["explanation"]:

            st.markdown(
                f"**Line {item.get('line', '?')}**"
            )

            st.code(
                item.get("code", ""),
                language="text"
            )

            st.write(
                item.get("meaning", "")
            )

    with tabs[1]:

        errors = result["errors"]

        if errors:

            for error in errors:

                st.warning(
                    f"{error.get('type', 'Issue')} | "
                    f"Line {error.get('line', 'Unknown')}"
                )

                st.write(error.get("description", ""))

                st.info(
                    error.get("solution", "")
                )

        else:

            st.success(
                "No issues identified by AI analysis."
            )

    with tabs[2]:

        corrected = result["corrected_code"]

        st.code(corrected)

        st.download_button(
            "Download Corrected Code",
            corrected,
            file_name="corrected_code.txt",
            mime="text/plain"
        )

        for correction in result["corrections"]:

            st.markdown(
                f"**{correction.get('description', '')}**"
            )

            st.write(
                correction.get("reason", "")
            )

    with tabs[3]:

        if original_code is not None:

            render_comparison(
                original_code,
                result["corrected_code"]
            )

    with tabs[4]:

        complexity = result["complexity"]

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Time Complexity",
                complexity.get("time", "Unknown")
            )

            st.write(
                complexity.get("time_explanation", "")
            )

        with col2:

            st.metric(
                "Space Complexity",
                complexity.get("space", "Unknown")
            )

            st.write(
                complexity.get("space_explanation", "")
            )

    with tabs[5]:

        for index, suggestion in enumerate(
            result["suggestions"],
            start=1
        ):

            st.markdown(
                f"**{index}.** {suggestion}"
            )

    st.divider()

    st.download_button(
        "Download JSON Report",
        json.dumps(
            result,
            indent=4,
            ensure_ascii=False
        ),
        file_name="analysis_report.json",
        mime="application/json"
    )