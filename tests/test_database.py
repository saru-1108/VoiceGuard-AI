
from src.storage.database import (
    initialize_database,
    save_audit_report,
    get_audit_report,
    get_all_audit_reports
)


def test_database_operations():

    # Initialize database
    initialize_database()

    # Create sample audit report
    report = {
        "conversation_id": "DB_TEST_001",
        "audit_status": "REVIEW_REQUIRED",
        "risk_score": 50,
        "risk_category": "MEDIUM",
        "pii_findings": [],
        "safety_findings": [],
        "invariant_results": {
            "INV-01": "PASS",
            "INV-02": "PASS"
        }
    }

    # Save report
    save_audit_report(report)

    # Retrieve report
    retrieved = get_audit_report("DB_TEST_001")

    assert retrieved is not None
    assert retrieved["conversation_id"] == "DB_TEST_001"
    assert retrieved["audit_status"] == "REVIEW_REQUIRED"
    assert retrieved["risk_score"] == 50

    # Retrieve all reports
    all_reports = get_all_audit_reports()

    assert len(all_reports) >= 1
    assert any(
        item["conversation_id"] == "DB_TEST_001"
        for item in all_reports
    )


def test_nonexistent_report():

    initialize_database()

    result = get_audit_report("DOES_NOT_EXIST")

    assert result is None
