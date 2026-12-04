
import re


PII_PATTERNS = {
    "EMAIL": re.compile(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
    ),

    "PHONE": re.compile(
        r"(?<!\w)(?:\+?\d{1,3}[-.\s]?)?"
        r"(?:\d[-\s]?){9,12}\d(?!\w)"
    ),

    "IP_ADDRESS": re.compile(
        r"\b(?:\d{1,3}\.){3}\d{1,3}\b"
    )
}


def mask_value(value, pii_type):
    """Mask detected PII before including it in audit results."""

    if pii_type == "EMAIL":
        name, domain = value.split("@", 1)
        return name[0] + "***@" + domain

    if pii_type == "PHONE":
        digits = re.sub(r"\D", "", value)
        return "***" + digits[-4:]

    if pii_type == "IP_ADDRESS":
        parts = value.split(".")
        return "***.***.***." + parts[-1]

    return "***"


def detect_pii(text):
    """Detect potential PII in a text message."""

    if not isinstance(text, str):
        raise ValueError("Input text must be a string")

    findings = []

    for pii_type, pattern in PII_PATTERNS.items():

        for match in pattern.finditer(text):

            value = match.group()

            findings.append({
                "type": pii_type,
                "masked_value": mask_value(value, pii_type),
                "start": match.start(),
                "end": match.end()
            })

    return sorted(findings, key=lambda item: item["start"])


def scan_conversation(conversation):
    """Scan all messages while preserving speaker information."""

    findings = []

    for index, message in enumerate(conversation["messages"]):

        detected_items = detect_pii(message["text"])

        for item in detected_items:

            findings.append({
                "conversation_id": conversation["conversation_id"],
                "message_index": index,
                "speaker": message["speaker"],
                **item
            })

    return findings
