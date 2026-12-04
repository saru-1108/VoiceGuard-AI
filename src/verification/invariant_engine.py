
def check_agent_pii(pii_findings, audit_status):
    """INV-01: Agent PII disclosures must require review."""

    agent_findings = [
        item for item in pii_findings
        if item.get("speaker") == "agent"
    ]

    if agent_findings and audit_status != "REVIEW_REQUIRED":
        return "FAIL"

    return "PASS"


def check_speaker_attribution(conversation, findings):
    """INV-02: Every finding must retain its correct speaker."""

    messages = conversation["messages"]

    for finding in findings:

        index = finding.get("message_index")

        if not isinstance(index, int) or not 0 <= index < len(messages):
            return "FAIL"

        if finding.get("speaker") != messages[index].get("speaker"):
            return "FAIL"

    return "PASS"


def check_rule_execution(configured_rules, evaluated_rules):
    """INV-03: Every configured rule must be evaluated."""

    return (
        "PASS"
        if set(configured_rules) == set(evaluated_rules)
        else "FAIL"
    )


def check_evidence_traceability(conversation, findings):
    """INV-04: Findings must point to valid source text."""

    messages = conversation["messages"]

    for finding in findings:

        index = finding.get("message_index")

        if not isinstance(index, int) or not 0 <= index < len(messages):
            return "FAIL"

        start = finding.get("start")
        end = finding.get("end")

        if (
            not isinstance(start, int)
            or not isinstance(end, int)
            or start < 0
            or end <= start
        ):
            return "FAIL"

        source_text = messages[index]["text"]

        if end > len(source_text):
            return "FAIL"

        evidence = finding.get("evidence")

        if not isinstance(evidence, str) or not evidence.strip():
            return "FAIL"

        if source_text[start:end] != evidence:
            return "FAIL"

    return "PASS"


def check_determinism(first_result, second_result):
    """INV-05: Identical audit runs must produce identical results."""

    return "PASS" if first_result == second_result else "FAIL"


def process_batch(conversations, audit_function):
    """INV-06: Process conversations independently and isolate failures."""

    results = []

    for conversation in conversations:

        conversation_id = (
            conversation.get("conversation_id", "UNKNOWN")
            if isinstance(conversation, dict)
            else "UNKNOWN"
        )

        try:
            result = audit_function(conversation)

            results.append({
                "conversation_id": conversation_id,
                "status": "SUCCESS",
                "result": result
            })

        except Exception as error:

            results.append({
                "conversation_id": conversation_id,
                "status": "FAILED",
                "error": "Conversation could not be processed.",
                "error_type": type(error).__name__
            })

    return results
