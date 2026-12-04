
from src.analysis.audit_pipeline import audit_conversation
from src.verification.invariant_engine import process_batch


def test_batch_processing():

    conversations = [
        # Conversation 1: Normal conversation
        {
            "conversation_id": "CALL_101",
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
            "conversation_id": "CALL_102",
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

    # Process all conversations
    results = process_batch(
        conversations,
        audit_conversation
    )

    # Check total number of results
    assert len(results) == 3

    # Check processing status
    assert results[0]["status"] == "SUCCESS"
    assert results[1]["status"] == "SUCCESS"
    assert results[2]["status"] == "FAILED"

    # Check normal conversation audit result
    assert results[0]["result"]["audit_status"] == "PASS"
    assert results[0]["result"]["risk_score"] == 0
    assert results[0]["result"]["risk_category"] == "LOW"

    # Check unsafe conversation audit result
    assert results[1]["result"]["audit_status"] == "REVIEW_REQUIRED"
    assert results[1]["result"]["risk_score"] == 50
    assert results[1]["result"]["risk_category"] == "MEDIUM"

    # Check failed conversation
    assert "error" in results[2]
