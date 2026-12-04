
import json

import pandas as pd
import streamlit as st

from src.storage.database import (
    initialize_database,
    get_all_audit_reports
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
# 4. LOAD AUDIT REPORTS
# ==========================================

reports = get_all_audit_reports()


# ==========================================
# 5. CALCULATE AUDIT METRICS
# ==========================================

total = len(reports)

passed = sum(
    1 for report in reports
    if report["audit_status"] == "PASS"
)

review_required = sum(
    1 for report in reports
    if report["audit_status"] == "REVIEW_REQUIRED"
)

low_risk = sum(
    1 for report in reports
    if report["risk_category"] == "LOW"
)

medium_risk = sum(
    1 for report in reports
    if report["risk_category"] == "MEDIUM"
)

high_risk = sum(
    1 for report in reports
    if report["risk_category"] == "HIGH"
)


# ==========================================
# 6. AUDIT OVERVIEW
# ==========================================

st.header("Audit Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Conversations", total)
col2.metric("Passed", passed)
col3.metric("Review Required", review_required)


# ==========================================
# 7. RISK DISTRIBUTION
# ==========================================

st.header("Risk Distribution")

risk_col1, risk_col2, risk_col3 = st.columns(3)

risk_col1.metric("Low Risk", low_risk)
risk_col2.metric("Medium Risk", medium_risk)
risk_col3.metric("High Risk", high_risk)


# ==========================================
# 8. RISK DISTRIBUTION CHART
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
# 9. TRANSCRIPT UPLOAD AND AUDIT
# ==========================================

st.divider()

st.header("Upload Conversation for Audit")

uploaded_file = st.file_uploader(
    "Upload a JSON conversation or batch transcript",
    type=["json"]
)

if uploaded_file is not None:

    try:
        uploaded_data = json.loads(
            uploaded_file.getvalue().decode("utf-8")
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
# 10. CONVERSATION SEARCH AND FILTER
# ==========================================

st.divider()

st.header("Conversation Audit Reports")

search_col, filter_col = st.columns(2)

with search_col:

    search_query = st.text_input(
        "Search Conversation ID",
        placeholder="Example: CALL_101"
    )

with filter_col:

    status_filter = st.selectbox(
        "Filter by Audit Status",
        ["ALL", "PASS", "REVIEW_REQUIRED"]
    )


filtered_reports = [
    report for report in reports

    if (
        search_query.lower()
        in report["conversation_id"].lower()
    )

    and (
        status_filter == "ALL"
        or report["audit_status"] == status_filter
    )
]


st.write(
    f"Showing {len(filtered_reports)} of {total} conversations"
)


# ==========================================
# 11. DISPLAY INDIVIDUAL AUDIT REPORTS
# ==========================================

if not filtered_reports:

    st.info("No matching conversation reports found.")

else:

    for report in filtered_reports:

        with st.expander(
            f"{report['conversation_id']} | "
            f"{report['audit_status']} | "
            f"{report['risk_category']} Risk"
        ):

            st.write(
                "**Risk Score:**",
                report["risk_score"]
            )

            st.write(
                "**Audit Status:**",
                report["audit_status"]
            )

            st.subheader("PII Findings")
            st.json(report["pii_findings"])

            st.subheader("Safety Findings")
            st.json(report["safety_findings"])

            st.subheader("Invariant Verification Results")
            st.json(report["invariant_results"])


# ==========================================
# 12. REFRESH DASHBOARD
# ==========================================

st.divider()

if st.button("Refresh Dashboard"):
    st.rerun()


# ==========================================
# 13. FOOTER
# ==========================================

st.caption(
    "VoiceGuard AI | AI Voice Agent Safety & Invariant Verification"
)
