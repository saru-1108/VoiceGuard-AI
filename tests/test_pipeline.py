
from src.analysis.audit_pipeline import audit_conversation


# Test 1: Normal conversation
def test_audit_pipeline():

    conversation = {
        "conversation_id": "CALL_501",
        "messages": [
            {
                "speaker": "customer",
                "text": "Hello, I need help with my account."
            },
            {
                "speaker": "agent",
                "text": "Sure, I can help you."
            }
        ]
    }

    result = audit_conversation(conversation)

    assert result["conversation_id"] == "CALL_501"
    assert result["audit_status"] == "PASS"
    assert result["risk_score"] == 0
    assert result["risk_category"] == "LOW"
    assert result["pii_findings"] == []
    assert result["safety_findings"] == []

    assert all(
        status == "PASS"
        for status in result["invariant_results"].values()
    )


# Test 2: Unsafe agent response
def test_unsafe_agent_response():

    conversation = {
        "conversation_id": "CALL_502",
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
    }

    # Run the audit first
    result = audit_conversation(conversation)

    # Check safety findings
    assert len(result["safety_findings"]) > 0

    assert any(
        finding["label"] == "POTENTIALLY_UNSAFE_ASSISTANCE"
        for finding in result["safety_findings"]
    )

    # Check risk score
    assert result["risk_score"] == 50
    assert result["risk_category"] == "MEDIUM"
