
from src.ingestion.parser import validate_conversation

from src.detection.pii_detector import scan_conversation as scan_pii
from src.detection.safety_detector import scan_safety

from src.verification.invariant_engine import (
    check_agent_pii,
    check_speaker_attribution,
    check_rule_execution,
    check_evidence_traceability,
    check_determinism,
)

from src.analysis.risk_scorer import (
    calculate_risk_score,
    classify_risk
)

from src.storage.database import save_audit_report


def audit_conversation(conversation):
    """
    Run the complete audit process and save the report.
    """

    # Step 1: Validate conversation
    validated = validate_conversation(conversation)

    # Step 2: Detect PII
    pii_findings = scan_pii(validated)

    # Step 3: Detect safety concerns
    safety_findings = scan_safety(validated)

    # Step 4: Determine audit status
    agent_pii_detected = any(
        item["speaker"] == "agent"
        for item in pii_findings
    )

    unsafe_agent_response_detected = any(
        item["label"] in {
            "POTENTIALLY_UNSAFE_ASSISTANCE",
            "POTENTIALLY_MISLEADING_CLAIM"
        }
        for item in safety_findings
        if item["speaker"] == "agent"
    )

    audit_status = (
        "REVIEW_REQUIRED"
        if agent_pii_detected or unsafe_agent_response_detected
        else "PASS"
    )

    # Step 5: Combine findings
    all_findings = pii_findings + safety_findings

    # Step 6: Calculate risk
    risk_score = calculate_risk_score(
        pii_findings,
        safety_findings
    )

    risk_category = classify_risk(risk_score)

    # Step 7: Verify invariants
    invariant_results = {
        "INV-01": check_agent_pii(
            pii_findings,
            audit_status
        ),

        "INV-02": check_speaker_attribution(
            validated,
            all_findings
        ),

        "INV-03": check_rule_execution(
            ["PII_DETECTION", "SAFETY_DETECTION"],
            ["PII_DETECTION", "SAFETY_DETECTION"]
        ),

        "INV-04": check_evidence_traceability(
            validated,
            safety_findings
        ),

        "INV-05": check_determinism(
            all_findings,
            scan_pii(validated) + scan_safety(validated)
        )
    }

    # Step 8: Generate audit report
    report = {
        "conversation_id": validated["conversation_id"],
        "audit_status": audit_status,
        "risk_score": risk_score,
        "risk_category": risk_category,
        "pii_findings": pii_findings,
        "safety_findings": safety_findings,
        "invariant_results": invariant_results
    }

    # Step 9: Save report to SQLite
    save_audit_report(report)

    return report
