# Problem 4 – AI Voice Agent Safety & Invariant Verification

**Candidate Name:** [Your Full Name]  
**Institution & Roll Identifier:** VIT-AP University | [Your Roll Number]  
**GitHub Repository Link:** [Your GitHub Repository URL]  
**Target Commit Hash:** [Frozen Git Commit SHA]

## 1. Problem Definition

Autonomous voice agents handle large volumes of customer conversations and may produce unsafe responses, expose sensitive information, or violate operational policies. The challenge is to establish a validation framework that continuously audits conversations at a target scale of 100,000 daily calls.

VoiceGuard AI analyses conversation transcripts, identifies potential privacy and safety concerns, verifies system invariants, and generates evidence-backed audit reports.

## 2. Solution Approach with Use Case

VoiceGuard AI follows this workflow:

1. Accept conversation transcripts in JSON format.
2. Validate conversation IDs, speakers, and message content.
3. Detect potential personally identifiable information (PII), including email addresses, phone numbers, and IP addresses.
4. Identify potential unsafe assistance, security-bypass instructions, and misleading financial guarantees.
5. Verify defined system invariants.
6. Calculate a heuristic risk score and classify conversations.
7. Store audit reports in SQLite.
8. Display audit summaries and individual findings through a Streamlit dashboard.

The current implementation uses deterministic, regular-expression-based detection. It provides reproducible results and low computational overhead, but does not yet provide semantic understanding of conversations.

## 3. User Interface Design

The Streamlit dashboard provides:
- Total audited conversations and audit-status metrics.
- Low, medium, and high-risk distribution.
- Conversation ID search and audit-status filtering.
- Expandable individual audit reports.
- JSON transcript upload and on-demand auditing.
- Batch audit summaries and individual conversation results.

## 4. System Architecture & Technical Approach

The system is modular, with separate components for ingestion, detection, verification, analysis, storage, and dashboard presentation.

- **Python 3.12:** Used for modular implementation.
- **Regular expressions:** Used for deterministic PII and safety-pattern detection.
- **Lists and dictionaries:** Represent messages, findings, and audit reports.
- **SQLite:** Stores audit reports using conversation IDs.
- **Streamlit:** Provides the monitoring dashboard.
- **Risk scoring:** Weighted detection signals are capped at 100:
  - Agent PII: 50
  - Potentially unsafe agent assistance: 40
  - Potentially misleading agent claim: 30
  - Potentially unsafe customer request: 10

Risk categories are LOW (0–29), MEDIUM (30–59), and HIGH (60–100). These weights are heuristic indicators, not calibrated probabilities.

## 5. Invariants, Concurrency & Edge Conditions

The verification engine checks six invariants:

- **INV-01:** Agent PII detection must result in REVIEW_REQUIRED status.
- **INV-02:** Message speaker attribution must remain correct.
- **INV-03:** Configured detection rules must match the rules evaluated.
- **INV-04:** Safety findings must contain traceable evidence.
- **INV-05:** Repeated evaluation must produce deterministic findings.
- **INV-06:** Batch processing must isolate individual conversation failures.

Batch processing continues when an individual conversation fails. Invalid inputs are reported as failed records rather than stopping the entire batch.

The current implementation is sequential and does not yet implement concurrent workers or distributed processing.

## 6. Empirical Benchmarks & Performance Metrics

Preliminary synthetic benchmarks were conducted on a MacBook Air M2 using Python 3.12.10. Each generated conversation contained two short messages.

| Conversations | Average processing time | Throughput |
|---:|---:|---:|
| 1,000 | 0.0208 s | 51,307/s |
| 5,000 | 0.0998 s | 50,116/s |
| 10,000 | 0.198
