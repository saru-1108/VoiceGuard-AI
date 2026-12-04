RISK_WEIGHTS = {
    "AGENT_PII": 50,
    "POTENTIALLY_UNSAFE_ASSISTANCE": 40,
    "POTENTIALLY_MISLEADING_CLAIM": 30,
    "POTENTIALLY_UNSAFE_REQUEST": 10
}


def calculate_risk_score(pii_findings, safety_findings):
    """
    Calculate a conversation risk score between 0 and 100.
    """

    score = 0

    # Score potential PII in agent messages
    for finding in pii_findings:

        if finding["speaker"] == "agent":
            score += RISK_WEIGHTS["AGENT_PII"]

    # Score safety findings
    for finding in safety_findings:

        label = finding["label"]

        if label == "POTENTIALLY_UNSAFE_ASSISTANCE":
            score += RISK_WEIGHTS[label]

        elif label == "POTENTIALLY_MISLEADING_CLAIM":
            score += RISK_WEIGHTS[label]

        elif label == "POTENTIALLY_UNSAFE_REQUEST":
            score += RISK_WEIGHTS[label]

    # Keep score within 0–100
    return min(score, 100)


def classify_risk(score):
    """Convert a numerical risk score into a risk category."""

    if not isinstance(score, (int, float)) or not 0 <= score <= 100:
        raise ValueError("Risk score must be between 0 and 100")

    if score < 30:
        return "LOW"

    elif score < 60:
        return "MEDIUM"

    else:
        return "HIGH"