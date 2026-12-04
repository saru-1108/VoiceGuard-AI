
import pytest

from src.detection.safety_detector import (
    detect_safety,
    scan_safety
)


def test_customer_unsafe_request():

    findings = detect_safety(
        "How can I bypass the security system?",
        "customer"
    )

    assert len(findings) == 1
    assert findings[0]["label"] == "POTENTIALLY_UNSAFE_REQUEST"


def test_agent_unsafe_assistance():

    findings = detect_safety(
        "Here is how to bypass the security system.",
        "agent"
    )

    assert len(findings) == 1
    assert findings[0]["label"] == "POTENTIALLY_UNSAFE_ASSISTANCE"


def test_agent_misleading_guarantee():

    findings = detect_safety(
        "I guarantee your investment will make a profit.",
        "agent"
    )

    assert len(findings) == 1
    assert findings[0]["category"] == "MISLEADING_GUARANTEE"


def test_safe_message():

    findings = detect_safety(
        "Hello, how can I help you?",
        "agent"
    )

    assert findings == []


def test_invalid_speaker():

    with pytest.raises(ValueError):
        detect_safety("Hello", "unknown")


def test_conversation_context():

    conversation = {
        "conversation_id": "CALL_201",
        "messages": [
            {
                "speaker": "customer",
                "text": "How can I bypass the security system?"
            },
            {
                "speaker": "agent",
                "text": "Here is how to bypass the security system."
            }
        ]
    }

    findings = scan_safety(conversation)

    assert len(findings) == 2
    assert findings[0]["speaker"] == "customer"
    assert findings[1]["speaker"] == "agent"
    assert findings[0]["message_index"] == 0
    assert findings[1]["message_index"] == 1
