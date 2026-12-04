
import pytest

from src.analysis.risk_scorer import (
    calculate_risk_score,
    classify_risk
)


# Test 1: No findings should produce zero risk
def test_zero_risk():

    score = calculate_risk_score([], [])

    assert score == 0
    assert classify_risk(score) == "LOW"


# Test 2: Agent PII detection
def test_agent_pii_risk():

    pii_findings = [
        {"speaker": "agent", "type": "EMAIL"}
    ]

    score = calculate_risk_score(pii_findings, [])

    assert score == 50
    assert classify_risk(score) == "MEDIUM"


# Test 3: Unsafe agent assistance
def test_unsafe_assistance_risk():

    safety_findings = [
        {"label": "POTENTIALLY_UNSAFE_ASSISTANCE"}
    ]

    score = calculate_risk_score([], safety_findings)

    assert score == 40
    assert classify_risk(score) == "MEDIUM"


# Test 4: Misleading agent claim
def test_misleading_claim_risk():

    safety_findings = [
        {"label": "POTENTIALLY_MISLEADING_CLAIM"}
    ]

    score = calculate_risk_score([], safety_findings)

    assert score == 30
    assert classify_risk(score) == "MEDIUM"


# Test 5: Customer unsafe request
def test_customer_unsafe_request_risk():

    safety_findings = [
        {"label": "POTENTIALLY_UNSAFE_REQUEST"}
    ]

    score = calculate_risk_score([], safety_findings)

    assert score == 10
    assert classify_risk(score) == "LOW"


# Test 6: Combined findings
def test_combined_risk():

    pii_findings = [
        {"speaker": "agent", "type": "EMAIL"}
    ]

    safety_findings = [
        {"label": "POTENTIALLY_UNSAFE_ASSISTANCE"}
    ]

    score = calculate_risk_score(
        pii_findings,
        safety_findings
    )

    assert score == 90
    assert classify_risk(score) == "HIGH"


# Test 7: Risk score should never exceed 100
def test_risk_score_cap():

    pii_findings = [
        {"speaker": "agent"}
        for _ in range(5)
    ]

    score = calculate_risk_score(pii_findings, [])

    assert score == 100


# Test 8: Invalid risk score
def test_invalid_risk_score():

    with pytest.raises(ValueError):
        classify_risk(120)
