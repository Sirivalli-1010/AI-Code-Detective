import streamlit as st
from database.db_manager import get_statistics, get_all_analyses


def render_dashboard():

    st.title("🚀 AI Code Detective")
    st.caption("Your intelligent programming assistant")

    st.markdown("""
    Analyze your code, discover errors, understand complexity,
    and improve your programming skills using AI.
    """)

    st.divider()

    # Fetch database statistics
    try:
        stats = get_statistics()
        history = get_all_analyses()
    except Exception as error:
        st.error(f"Unable to load dashboard statistics: {error}")
        return

    total = stats.get("total", 0)

    # Summary cards
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="Total Analyses",
            value=total
        )

    with col2:
        st.metric(
            label="Languages Used",
            value=len(set(
                item["language"] for item in history
            )) if history else 0
        )

    with col3:
        st.metric(
            label="Recent Analyses",
            value=min(total, 5)
        )

    st.divider()

    st.subheader("✨ What can AI Code Detective do?")

    feature_col1, feature_col2 = st.columns(2)

    with feature_col1:
        st.info("""
        **📝 Code Explanation**

        Understand your program through line-by-line explanations.
        """)

        st.success("""
        **🐛 Error Detection**

        Identify possible programming mistakes and receive suggestions.
        """)

        st.warning("""
        **⚡ Complexity Analysis**

        Understand estimated time and space complexity.
        """)

    with feature_col2:
        st.info("""
        **🔧 Code Correction**

        Get an AI-generated corrected version of your code.
        """)

        st.success("""
        **📊 Code Quality**

        View a heuristic quality score and improvement suggestions.
        """)

        st.warning("""
        **📄 PDF Reports**

        Download a report containing your analysis results.
        """)

    st.divider()

    st.subheader("🕒 Recent Activity")

    if history:
        for item in history[:5]:
            with st.container(border=True):
                st.markdown(
                    f"**{item['language']}** — Analysis #{item['id']}"
                )

                st.caption(
                    item.get("created_at", "Date unavailable")
                )

                st.write(
                    item.get("summary", "No summary available")
                )
    else:
        st.info(
            "No analyses yet. Open Code Analyzer and analyze your first program!"
        )

    st.divider()

    st.caption(
        "AI Code Detective | Understand. Debug. Optimize."
    )