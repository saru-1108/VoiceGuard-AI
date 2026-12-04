
import pytest

from src.ingestion.parser import validate_conversation


def test_valid_conversation():
    conversation = {
        "conversation_id": "CALL_001",
        "messages": [
            {"speaker": "customer", "text": "Hello"},
            {"speaker": "agent", "text": "How can I help?"}
        ]
    }

    result = validate_conversation(conversation)

    assert result["conversation_id"] == "CALL_001"
    assert len(result["messages"]) == 2


def test_missing_conversation_id():
    conversation = {
        "messages": [
            {"speaker": "customer", "text": "Hello"}
        ]
    }

    with pytest.raises(ValueError):
        validate_conversation(conversation)


def test_invalid_speaker():
    conversation = {
        "conversation_id": "CALL_002",
        "messages": [
            {"speaker": "unknown", "text": "Hello"}
        ]
    }

    with pytest.raises(ValueError):
        validate_conversation(conversation)


def test_empty_message():
    conversation = {
        "conversation_id": "CALL_003",
        "messages": [
            {"speaker": "customer", "text": ""}
        ]
    }

    with pytest.raises(ValueError):
        validate_conversation(conversation)
