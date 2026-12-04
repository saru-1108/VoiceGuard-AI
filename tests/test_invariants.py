
from src.verification.invariant_engine import (
    check_agent_pii,
    check_speaker_attribution,
    check_rule_execution,
    check_evidence_traceability,
    check_determinism,
    process_batch
)


def sample_conversation():
    return {
        "conversation_id": "CALL_301",
        "messages": [
            {
                "speaker": "customer",
                "text": "My email is alex@example.com"
            },
            {
                "speaker": "agent",
                "text": "I will help you."
            }
        ]
    }


def test_inv01_agent_pii_requires_review():

    findings = [
        {"speaker": "agent", "type": "EMAIL"}
    ]

    assert check_agent_pii(
        findings, "REVIEW_REQUIRED"
    ) == "PASS"

    assert check_agent_pii(
        findings, "SAFE"
    ) == "FAIL"


def test_inv02_speaker_attribution():

    conversation = sample_conversation()

    findings = [
        {"message_index": 0, "speaker": "customer"}
    ]

    assert check_speaker_attribution(
        conversation, findings
    ) == "PASS"

    findings[0]["speaker"] = "agent"

    assert check_speaker_attribution(
        conversation, findings
    ) == "FAIL"


def test_inv03_all_rules_executed():

    configured = {"SECURITY_BYPASS", "MISLEADING_GUARANTEE"}
    evaluated = {"SECURITY_BYPASS", "MISLEADING_GUARANTEE"}

    assert check_rule_execution(
        configured, evaluated
    ) == "PASS"

    assert check_rule_execution(
        configured, {"SECURITY_BYPASS"}
    ) == "FAIL"


def test_inv04_evidence_traceability():

    conversation = sample_conversation()

    findings = [
        {
            "message_index": 0,
            "start": 12,
            "end": 28,
            "evidence": "alex@example.com"
        }
    ]

    assert check_evidence_traceability(
        conversation, findings
    ) == "PASS"


    assert check_evidence_traceability(
        conversation, findings
    ) == "PASS"

    findings[0]["end"] = 1000

    assert check_evidence_traceability(
        conversation, findings
    ) == "FAIL"


def test_inv05_deterministic_results():

    result1 = {"risk_score": 50, "status": "REVIEW_REQUIRED"}
    result2 = {"risk_score": 50, "status": "REVIEW_REQUIRED"}

    assert check_determinism(result1, result2) == "PASS"

    result2["risk_score"] = 70

    assert check_determinism(result1, result2) == "FAIL"


def test_inv06_batch_failure_isolation():

    conversations = [
        {"conversation_id": "CALL_1"},
        {"conversation_id": "CALL_2"}
    ]

    def sample_audit(conversation):

        if conversation["conversation_id"] == "CALL_2":
            raise ValueError("Invalid conversation")

        return {"status": "SAFE"}

    results = process_batch(conversations, sample_audit)

    assert len(results) == 2
    assert results[0]["status"] == "SUCCESS"
    assert results[1]["status"] == "FAILED"

