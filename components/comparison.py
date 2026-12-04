import streamlit as st
import difflib


def render_comparison(original_code, corrected_code):

    st.markdown("## 🔄 Code Comparison")

    st.caption(
        "Compare your original and corrected programs."
    )

    original_lines = original_code.splitlines()

    corrected_lines = corrected_code.splitlines()

    matcher = difflib.SequenceMatcher(
        None,
        original_lines,
        corrected_lines
    )

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Original Code")

        st.code(
            original_code,
            language="text"
        )

    with col2:

        st.subheader("Corrected Code")

        st.code(
            corrected_code,
            language="text"
        )

    st.divider()

    st.subheader("Change Details")

    operations = matcher.get_opcodes()

    for tag, i1, i2, j1, j2 in operations:

        if tag == "equal":

            continue

        elif tag == "replace":

            st.error(
                "REMOVED:\n" +
                "\n".join(original_lines[i1:i2])
            )

            st.success(
                "ADDED:\n" +
                "\n".join(corrected_lines[j1:j2])
            )

        elif tag == "delete":

            st.error(
                "REMOVED:\n" +
                "\n".join(original_lines[i1:i2])
            )

        elif tag == "insert":

            st.success(
                "ADDED:\n" +
                "\n".join(corrected_lines[j1:j2])
            )