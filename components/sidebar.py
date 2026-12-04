import streamlit as st


def render_sidebar():

    with st.sidebar:

        st.title("🔍 Code Detective")

        st.caption("AI-Powered Programming Assistant")

        st.divider()

        page = st.radio(
            "NAVIGATION",
            [
                "Dashboard",
                "Code Analyzer",
                "Analysis History",
                "About"
            ]
        )

        st.divider()

        st.markdown("### 🛠️ Platform")

        st.caption("Version 1.0.0")

        st.caption("Powered by Gemini AI")

        st.markdown("---")

        st.caption("Understand. Debug. Optimize.")

    return page