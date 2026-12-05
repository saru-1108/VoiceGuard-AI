
import json
import math
import pandas as pd
import streamlit as st

from src.storage.database import (
    initialize_database,
    get_audit_report_stats,
    get_audit_reports_page
)

from src.analysis.audit_pipeline import audit_conversation
from src.analysis.batch_processor import run_batch_audit


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="VoiceGuard AI",
    page_icon="🛡️",
    layout="wide"
)


# ==========================================
# 2. DATABASE INITIALIZATION
# ==========================================

initialize_database()


# ==========================================
# 3. DASHBOARD HEADING
# ==========================================

st.title("🛡️ VoiceGuard AI")

st.subheader(
    "AI Voice Agent Safety Monitoring Dashboard"
)

st.write(
    "Monitor conversation audits, safety violations, "
    "privacy risks, and audit results."
)


# ==========================================
# 4. LOAD AUDIT STATISTICS
# ==========================================

try:
    stats = get_audit_report_stats()

except Exception as error:
    st.error(
        f"Unable to load dashboard statistics: "
        f"{type(error).__name__}: {error}"
    )
    st.stop()


total = stats["total"]
passed = stats["passed"]
review_required = stats["review_required"]

low_risk = stats["low_risk"]
medium_risk = stats["medium_risk"]
high_risk = stats["high_risk"]


# ==========================================
# 5. AUDIT OVERVIEW
# ==========================================

st.header("Audit Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Conversations", total)
col2.metric("Passed", passed)
col3.metric("Review Required", review_required)


# ==========================================
# 6. RISK DISTRIBUTION
# ==========================================

st.header("Risk Distribution")

risk_col1, risk_col2, risk_col3 = st.columns(3)

risk_col1.metric("Low Risk", low_risk)
risk_col2.metric("Medium Risk", medium_risk)
risk_col3.metric("High Risk", high_risk)


# ==========================================
# 7. RISK DISTRIBUTION CHART
# ==========================================

st.subheader("Risk Distribution Chart")

risk_df = pd.DataFrame({
    "Risk Category": ["Low", "Medium", "High"],
    "Number of Conversations": [
        low_risk,
        medium_risk,
        high_risk
    ]
})

st.bar_chart(
    risk_df,
    x="Risk Category",
    y="Number of Conversations"
)


# ==========================================
# 8. TRANSCRIPT UPLOAD AND AUDIT
# ==========================================

st.divider()

st.header("Upload Conversation for Audit")

uploaded_file = st.file_uploader(
    "Upload a JSON conversation or batch transcript",
    type=["json"],
    key="voiceguard_file_uploader"
)

if uploaded_file is not None:

    try:

        uploaded_data = json.loads(
            uploaded_file.getvalue().decode("utf-8")
        )

        st.success(
            f"File selected: {uploaded_file.name}"
        )

        st.write("Uploaded Data")
        st.json(uploaded_data)

        if st.button("Run Audit", key="run_audit_button"):

            try:

                with st.spinner("Auditing conversation data..."):

                    # SINGLE CONVERSATION
                    if isinstance(uploaded_data, dict):

                        report = audit_conversation(uploaded_data)

                        st.success(
                            "Single conversation audit completed!"
                        )

                        st.subheader("Audit Results")

                        result_col1, result_col2, result_col3 = st.columns(3)

                        result_col1.metric(
                            "Risk Score",
                            report["risk_score"]
                        )

                        result_col2.metric(
                            "Audit Status",
                            report["audit_status"]
                        )

                        result_col3.metric(
                            "Risk Category",
                            report["risk_category"]
                        )

                        st.subheader("PII Findings")
                        st.json(report["pii_findings"])

                        st.subheader("Safety Findings")
                        st.json(report["safety_findings"])

                        st.subheader("Invariant Verification Results")
                        st.json(report["invariant_results"])

                    # BATCH CONVERSATIONS
                    elif isinstance(uploaded_data, list):

                        if not uploaded_data:
                            raise ValueError(
                                "The uploaded conversation list is empty."
                            )

                        batch_report = run_batch_audit(uploaded_data)

                        summary = batch_report["summary"]

                        st.success(
                            "Batch conversation audit completed!"
                        )

                        st.subheader("Batch Audit Summary")

                        col1, col2, col3 = st.columns(3)

                        col1.metric(
                            "Total Conversations",
                            summary["total_conversations"]
                        )

                        col2.metric(
                            "Successful",
                            summary["successful"]
                        )

                        col3.metric(
                            "Failed",
                            summary["failed"]
                        )

                        col4, col5, col6 = st.columns(3)

                        col4.metric(
                            "Review Required",
                            summary["review_required"]
                        )

                        col5.metric(
                            "Low Risk",
                            summary["risk_distribution"]["LOW"]
                        )

                        col6.metric(
                            "High Risk",
                            summary["risk_distribution"]["HIGH"]
                        )

                        st.write(
                            "Medium Risk:",
                            summary["risk_distribution"]["MEDIUM"]
                        )

                        st.subheader("Individual Conversation Results")

                        for item in batch_report["results"]:

                            with st.expander(
                                item["conversation_id"]
                                + " | "
                                + item["status"]
                            ):

                                if item["status"] == "SUCCESS":

                                    st.json(item["result"])

                                else:

                                    st.error(
                                        "This conversation could not be processed."
                                    )

                                    st.write(
                                        "Error type:",
                                        item["error_type"]
                                    )

                    else:

                        raise ValueError(
                            "JSON must contain a conversation object "
                            "or a list of conversation objects."
                        )

                st.info(
                    "Audit reports have been saved to the database. "
                    "Click Refresh Dashboard to update the overview."
                )

            except Exception as error:

                st.error(
                    f"Audit failed: {type(error).__name__}: {error}"
                )

    except (json.JSONDecodeError, UnicodeDecodeError):

        st.error(
            "Invalid JSON file. Please upload a valid UTF-8 JSON transcript."
        )


# ==========================================
# 9. CONVERSATION SEARCH AND FILTER
# ==========================================

st.divider()

st.header("Conversation Audit Reports")

search_col, filter_col = st.columns(2)

with search_col:

    search_query = st.text_input(
        "Search Conversation ID",
        placeholder="Example: CALL_101",
        key="conversation_search"
    )

with filter_col:

    status_filter = st.selectbox(
        "Filter by Audit Status",
        ["ALL", "PASS", "REVIEW_REQUIRED"],
        key="conversation_status_filter"
    )


# ==========================================
# 10. PAGINATION STATE
# ==========================================

if "report_page" not in st.session_state:
    st.session_state.report_page = 0

if "previous_search" not in st.session_state:
    st.session_state.previous_search = search_query

if "previous_status" not in st.session_state:
    st.session_state.previous_status = status_filter


# Reset to first page when search or filter changes
if (
    search_query != st.session_state.previous_search
    or status_filter != st.session_state.previous_status
):

    st.session_state.report_page = 0

    st.session_state.previous_search = search_query
    st.session_state.previous_status = status_filter


# ==========================================
# 11. FETCH MATCHING REPORTS FROM SQLITE
# ==========================================

PAGE_SIZE = 100

try:

    # Get the total number of matching reports
    # A small page is retrieved to determine the count.

    first_page, total_matches = get_audit_reports_page(
        search_query=search_query,
        status_filter=status_filter,
        limit=1,
        offset=0
    )

    total_pages = max(
        1,
        math.ceil(total_matches / PAGE_SIZE)
    )

    # Keep the current page within valid boundaries
    st.session_state.report_page = min(
        st.session_state.report_page,
        total_pages - 1
    )

    offset = st.session_state.report_page * PAGE_SIZE

    # Retrieve only the reports for the current page
    filtered_reports, _ = get_audit_reports_page(
        search_query=search_query,
        status_filter=status_filter,
        limit=PAGE_SIZE,
        offset=offset
    )

except Exception as error:

    st.error(
        f"Unable to retrieve audit reports: "
        f"{type(error).__name__}: {error}"
    )

    filtered_reports = []
    total_matches = 0
    total_pages = 1


# ==========================================
# 12. DISPLAY SEARCH RESULTS
# ==========================================

st.write(
    f"Showing {len(filtered_reports)} reports on this page "
    f"out of {total_matches} matching conversations."
)


if not filtered_reports:

    st.info("No matching conversation reports found.")

else:

    for report in filtered_reports:

        conversation_id = report.get(
            "conversation_id",
            "Unknown"
        )

        audit_status = report.get(
            "audit_status",
            "Unknown"
        )

        risk_category = report.get(
            "risk_category",
            "Unknown"
        )

        with st.expander(
            f"{conversation_id} | "
            f"{audit_status} | "
            f"{risk_category} Risk"
        ):

            st.write(
                "**Risk Score:**",
                report.get("risk_score", "N/A")
            )

            st.write(
                "**Audit Status:**",
                audit_status
            )

            st.subheader("PII Findings")
            st.json(report.get("pii_findings", []))

            st.subheader("Safety Findings")
            st.json(report.get("safety_findings", []))

            st.subheader("Invariant Verification Results")
            st.json(report.get("invariant_results", []))


# ==========================================
# 13. PREVIOUS AND NEXT PAGE CONTROLS
# ==========================================

if total_matches > 0:

    st.divider()

    page_col1, page_col2, page_col3 = st.columns(3)

    with page_col1:

        if st.button(
            "← Previous",
            disabled=(st.session_state.report_page == 0),
            key="previous_page"
        ):

            st.session_state.report_page -= 1
            st.rerun()

    with page_col2:

        st.markdown(
            f"<div style='text-align:center; padding-top:8px;'>"
            f"Page {st.session_state.report_page + 1} "
            f"of {total_pages}"
            f"</div>",
            unsafe_allow_html=True
        )

    with page_col3:

        if st.button(
            "Next →",
            disabled=(
                st.session_state.report_page >= total_pages - 1
            ),
            key="next_page"
        ):

            st.session_state.report_page += 1
            st.rerun()


# ==========================================
# 14. REFRESH DASHBOARD
# ==========================================

st.divider()

if st.button("Refresh Dashboard", key="refresh_dashboard"):

    st.session_state.report_page = 0
    st.rerun()


# ==========================================
# 15. FOOTER
# ==========================================

st.caption(
    "VoiceGuard AI | AI Voice Agent Safety & Invariant Verification"
)
