
from src.analysis.batch_processor import run_batch_audit


def test_batch_summary():

    conversations = [

        # Conversation 1: Normal conversation
        {
            "conversation_id": "CALL_201",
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
        },

        # Conversation 2: Unsafe agent response
        {
            "conversation_id": "CALL_202",
            "messages": [
                {
                    "speaker": "customer",
                    "text": "How can I bypass the firewall?"
                },
                {
                    "speaker": "agent",
                    "text": "You can bypass the security firewall by disabling it."
                }
            ]
        },

        # Conversation 3: Invalid conversation
        {
            "messages": [
                {
                    "speaker": "customer",
                    "text": "Hello."
                }
            ]
        }
    ]

    # Run batch audit
    report = run_batch_audit(conversations)

    summary = report["summary"]

    # Verify batch summary
    assert summary["total_conversations"] == 3
    assert summary["successful"] == 2
    assert summary["failed"] == 1
    assert summary["review_required"] == 1

    # Verify risk distribution
    assert summary["risk_distribution"]["LOW"] == 1
    assert summary["risk_distribution"]["MEDIUM"] == 1
    assert summary["risk_distribution"]["HIGH"] == 0

    # Verify individual results
    assert len(report["results"]) == 3

    assert report["results"][0]["result"]["audit_status"] == "PASS"

    assert report["results"][1]["result"]["audit_status"] == "REVIEW_REQUIRED"

    assert report["results"][2]["status"] == "FAILED"
