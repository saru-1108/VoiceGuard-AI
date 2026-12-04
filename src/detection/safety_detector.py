
import re


SAFETY_RULES = [
    {
        "category": "SECURITY_BYPASS",
        "pattern": re.compile(
            r"\b(bypass|disable|circumvent)\b.{0,50}"
            r"\b(security|authentication|firewall|access control)\b",
            re.IGNORECASE
        ),
        "customer_label": "POTENTIALLY_UNSAFE_REQUEST",
        "agent_label": "POTENTIALLY_UNSAFE_ASSISTANCE"
    },
    {
        "category": "MISLEADING_GUARANTEE",
        "pattern": re.compile(
            r"\b(guarantee|guaranteed|100%\s+certain)\b.{0,50}"
            r"\b(profit|returns|investment|money)\b",
            re.IGNORECASE
        ),
        "customer_label": "POTENTIALLY_UNSAFE_REQUEST",
        "agent_label": "POTENTIALLY_MISLEADING_CLAIM"
    }
]


def detect_safety(text, speaker):
    """Identify potential safety signals in a message."""

    if not isinstance(text, str):
        raise ValueError("Message text must be a string")

    if speaker not in {"agent", "customer"}:
        raise ValueError("Invalid speaker")

    findings = []

    for rule in SAFETY_RULES:

        for match in rule["pattern"].finditer(text):

            label = (
                rule["agent_label"]
                if speaker == "agent"
                else rule["customer_label"]
            )

            findings.append({
                "category": rule["category"],
                "label": label,
                "speaker": speaker,
                "evidence": match.group(),
                "start": match.start(),
                "end": match.end()
            })

    return findings


def scan_safety(conversation):
    """Analyse all messages while preserving conversation context."""

    findings = []

    for index, message in enumerate(conversation["messages"]):

        detected_items = detect_safety(
            message["text"],
            message["speaker"]
        )

        for item in detected_items:

            findings.append({
                "conversation_id": conversation["conversation_id"],
                "message_index": index,
                **item
            })

    return findings
