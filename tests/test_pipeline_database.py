
from src.analysis.audit_pipeline import audit_conversation
from src.storage.database import get_audit_report


def test_audit_pipeline_saves_report():

    conversation = {
        "conversation_id": "PIPELINE_DB_001",
        "messages": [
            {
                "speaker": "customer",
                "text": "Hello, I need help."
            },
            {
                "speaker": "agent",
                "text": "Sure, I can help you."
            }
        ]
    }

    # Run the audit pipeline
    report = audit_conversation(conversation)

    # Retrieve the automatically saved report
    stored_report = get_audit_report("PIPELINE_DB_001")

    # Verify database storage
    assert stored_report is not None
    assert stored_report["conversation_id"] == "PIPELINE_DB_001"

    # Verify stored and returned reports match
    assert stored_report == report
