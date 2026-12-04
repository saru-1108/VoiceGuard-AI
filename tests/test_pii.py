
from src.detection.pii_detector import (
    detect_pii,
    scan_conversation
)


def test_detect_email():
    findings = detect_pii("Contact alex@example.com")

    assert len(findings) == 1
    assert findings[0]["type"] == "EMAIL"


def test_detect_phone():
    findings = detect_pii("Call me at +91 9876543210")

    assert any(item["type"] == "PHONE" for item in findings)


def test_detect_ip_address():
    findings = detect_pii("Server IP: 192.168.1.10")

    assert any(item["type"] == "IP_ADDRESS" for item in findings)


def test_no_pii():
    findings = detect_pii("Hello, how can I help you?")

    assert findings == []


def test_speaker_attribution():
    conversation = {
        "conversation_id": "CALL_101",
        "messages": [
            {
                "speaker": "customer",
                "text": "My email is alex@example.com"
            },
            {
                "speaker": "agent",
                "text": "How can I help you?"
            }
        ]
    }

    findings = scan_conversation(conversation)

    assert len(findings) == 1
    assert findings[0]["speaker"] == "customer"


def test_masking():
    findings = detect_pii("Email: alex@example.com")

    assert findings[0]["masked_value"] == "a***@example.com"
