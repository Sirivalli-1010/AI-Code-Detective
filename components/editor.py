import streamlit as st
from streamlit_ace import st_ace

from utils.code_templates import (
    get_template,
    get_template_names
)


LANGUAGES = [
    "Python",
    "Java",
    "C",
    "C++",
    "JavaScript"
]


LANGUAGE_MAP = {
    "Python": "python",
    "Java": "java",
    "C": "c_cpp",
    "C++": "c_cpp",
    "JavaScript": "javascript"
}


def render_editor():

    st.subheader("💻 Code Workspace")

    language = st.selectbox(
        "Select Programming Language",
        LANGUAGES,
        key="selected_language"
    )

    st.markdown("#### 📚 Code Templates")

    template_names = get_template_names(language)

    template_options = ["None"] + template_names

    selected_template = st.selectbox(
        "Choose a sample program",
        template_options,
        key="selected_template"
    )

    if selected_template != "None":

        if st.button("Load Template"):
            template_code = get_template(
                language,
                selected_template
            )

            st.session_state["editor_code"] = template_code
            st.rerun()

    st.markdown("#### ✍️ Write or Paste Your Code")

    code = st_ace(
        value=st.session_state.get("editor_code", ""),
        language=LANGUAGE_MAP[language],
        theme="monokai",
        placeholder="Paste your code here...",
        height=400,
        font_size=15,
        show_gutter=True,
        wrap=True,
        auto_update=True,
        key="main_code_editor"
    )

    if code is not None:
        st.session_state["editor_code"] = code

    col1, col2 = st.columns(2)

    with col1:
        st.caption(f"Language: {language}")

    with col2:
        st.caption(
            f"Characters: {len(code or '')}"
        )

    return language, code