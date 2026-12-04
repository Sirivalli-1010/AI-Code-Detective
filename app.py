import streamlit as st

from modules.static_validator import validate_code
from modules.ai_engine import CodeAnalyzer

from components.dashboard import render_dashboard
from components.sidebar import render_sidebar
from components.editor import render_editor
from components.results import render_results

from utils.quality_scorer import calculate_quality_score
from utils.pdf_report import generate_pdf_report

from database.db_manager import (
    initialize_database,
    save_analysis,
    get_all_analyses,
    get_analysis_by_id,
    delete_analysis
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Code Detective",
    page_icon="🔍",
    layout="wide"
)


# --------------------------------------------------
# INITIALIZE DATABASE
# --------------------------------------------------

initialize_database()


# --------------------------------------------------
# LOAD CSS
# --------------------------------------------------

def load_css():

    try:
        with open("assets/style.css", encoding="utf-8") as file:
            st.markdown(
                f"<style>{file.read()}</style>",
                unsafe_allow_html=True
            )

    except FileNotFoundError:
        st.warning("CSS file not found. Default styling will be used.")


load_css()


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

page = render_sidebar()


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    render_dashboard()


# --------------------------------------------------
# CODE ANALYZER
# --------------------------------------------------

elif page == "Code Analyzer":

    st.title("💻 Code Analyzer")

    st.write(
        "Analyze, debug and optimize your source code using AI."
    )

    language, code = render_editor()

    if st.button(
        "🔍 Analyze Code",
        type="primary",
        use_container_width=True
    ):

        if not code or not code.strip():

            st.warning("Please enter your source code.")

        elif len(code) > 20000:

            st.error(
                "Your code is too large. "
                "Please keep it under 20,000 characters."
            )

        else:

            try:

                with st.spinner(
                    "🧠 AI Detective is analyzing your program..."
                ):

                    # Static validation
                    validation = validate_code(
                        code,
                        language
                    )

                    # Code quality analysis
                    quality = calculate_quality_score(
                        code,
                        language
                    )

                    # Gemini AI analysis
                    analyzer = CodeAnalyzer()

                    result = analyzer.analyze(
                        code,
                        language
                    )

                    # Save analysis to database
                    record_id = save_analysis(
                        language,
                        code,
                        result
                    )

                    # Store results in session state
                    st.session_state["analysis_result"] = result

                    st.session_state["submitted_code"] = code

                    st.session_state["submitted_language"] = language

                    st.session_state["quality_result"] = quality

                    st.session_state["validation_result"] = validation

                    st.session_state["current_record_id"] = record_id

                    st.session_state["show_history_result"] = False

                st.success("Analysis completed successfully!")

            except Exception as error:

                st.error("Analysis failed.")

                with st.expander("Technical error details"):

                    st.code(str(error))

    # Display analysis results
    if "analysis_result" in st.session_state:

        result = st.session_state["analysis_result"]

        original = st.session_state.get("submitted_code")

        quality = st.session_state.get("quality_result")

        validation = st.session_state.get("validation_result")

        render_results(
            result,
            original,
            quality,
            validation
        )

        # Generate PDF report
        if original and st.session_state.get("submitted_language"):

            try:

                pdf_data = generate_pdf_report(
                    st.session_state["submitted_language"],
                    original,
                    result,
                    quality,
                    validation
                )

                st.download_button(
                    "📄 Download Professional PDF Report",
                    data=pdf_data,
                    file_name="AI_Code_Detective_Report.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )

            except Exception as error:

                st.error("Unable to generate PDF report.")

                with st.expander("PDF error details"):
                    st.code(str(error))


# --------------------------------------------------
# ANALYSIS HISTORY
# --------------------------------------------------

elif page == "Analysis History":

    st.title("📚 Analysis History")

    st.write(
        "Access your previously analyzed programs."
    )

    search = st.text_input(
        "🔎 Search by language, code or description"
    )

    records = get_all_analyses(search)

    if not records:

        st.info("No analysis records found.")

    else:

        st.success(
            f"{len(records)} analysis records found."
        )

        for record in records:

            with st.expander(
                f"#{record['id']} | {record['language']} | "
                f"{record['created_at']}"
            ):

                st.markdown("### Program Summary")

                st.write(record["summary"])

                st.markdown("### Original Code")

                st.code(
                    record["original_code"],
                    language="text"
                )

                col1, col2 = st.columns(2)

                with col1:

                    if st.button(
                        "View Full Analysis",
                        key=f"view_{record['id']}"
                    ):

                        selected = get_analysis_by_id(
                            record["id"]
                        )

                        if selected:

                            st.session_state["analysis_result"] = (
                                selected["analysis_result"]
                            )

                            st.session_state["submitted_code"] = (
                                selected["original_code"]
                            )

                            st.session_state["submitted_language"] = (
                                selected["language"]
                            )

                            st.session_state["show_history_result"] = True

                            st.rerun()

                with col2:

                    if st.button(
                        "🗑️ Delete",
                        key=f"delete_{record['id']}"
                    ):

                        delete_analysis(record["id"])

                        st.success("Record deleted.")

                        st.rerun()

    # Display selected historical analysis
    if st.session_state.get("show_history_result"):

        st.divider()

        st.subheader("Selected Analysis")

        render_results(
            st.session_state["analysis_result"],
            st.session_state.get("submitted_code")
        )


# --------------------------------------------------
# ABOUT
# --------------------------------------------------

elif page == "About":

    st.title("ℹ️ About AI Code Detective")

    st.markdown("""
    ## Your Personal AI Programming Assistant

    AI Code Detective is an AI-powered code analysis platform
    designed to help students and developers understand,
    debug, and improve their programs.

    ### Core Capabilities

    - Line-by-line code explanation
    - Programming error identification
    - AI-generated code correction
    - Time and space complexity estimation
    - Code quality scoring
    - Optimization suggestions
    - Analysis history
    - Original and corrected code comparison
    - PDF report generation

    ### Technology Stack

    | Component | Technology |
    |---|---|
    | Frontend | Streamlit |
    | Programming Language | Python |
    | AI Engine | Google Gemini API |
    | Database | SQLite |
    | Code Editor | Streamlit Ace |
    | PDF Generation | ReportLab |

    ### Important Note

    AI-generated explanations, corrections, and complexity
    estimates may contain mistakes. Always review the output
    before using generated code.

    This application analyzes code but does not execute
    arbitrary user programs.
    """)

    st.divider()

    st.caption(
        "AI Code Detective — Understand. Debug. Optimize."
    )