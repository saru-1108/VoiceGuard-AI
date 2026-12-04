# VoiceGuard AI – AI Voice Agent Safety & Invariant Verification

**Candidate Name:** A. Sarvani  
**Institution & Roll Identifier:** VIT-AP University | 23BCE9075  
**GitHub Repository Link:** https://github.com/saru-1108/VoiceGuard-AI  
**Target Commit Hash:** To be provided separately in the challenge submission form.

## 1. Problem Definition

Autonomous AI voice agents handle large volumes of customer interactions. They may expose sensitive information, provide unsafe assistance, or make misleading claims. VoiceGuard AI addresses Problem 4 by providing an automated framework to audit conversation transcripts, identify potential safety and privacy risks, verify system invariants, and generate evidence-backed reports.

## 2. Solution Approach & Use Case

VoiceGuard AI accepts conversation transcripts in JSON format and processes them through a modular audit pipeline.

The system:
- Validates and normalizes conversation data.
- Detects email addresses, phone numbers, and IP addresses using regular expressions.
- Identifies potentially unsafe requests, unsafe agent assistance, and misleading guarantees.
- Applies deterministic invariants to verify audit conditions.
- Calculates a heuristic risk score and assigns a risk category.
- Stores audit reports in an SQLite database.
- Supports batch processing with individual failure isolation.

For example, an agent response containing a customer's sensitive information is flagged for review, with evidence recorded in the audit report.

## 3. User Interface Design

A Streamlit dashboard provides transcript upload, batch audit execution, summary metrics, risk distribution charts, report inspection, and access to previously stored audit reports.

## 4. System Architecture & Technical Approach

The application follows a modular Python architecture:

- **Ingestion:** Validates and normalizes JSON transcripts.
- **Detection:** Uses regular-expression-based PII and safety detectors.
- **Verification:** Checks deterministic system invariants.
- **Analysis:** Combines findings, calculates risk scores, and processes batches.
- **Storage:** Uses SQLite for persistent audit reports.
- **Dashboard:** Uses Streamlit for interactive monitoring.

Python was selected for rapid development and its testing ecosystem. SQLite provides lightweight persistent storage, while Streamlit enables a simple monitoring interface.

Risk scoring uses heuristic weights: agent PII exposure (50), potentially unsafe agent assistance (40), misleading agent claims (30), and potentially unsafe customer requests (10). Scores are capped at 100. Categories are LOW (0–29), MEDIUM (30–59), and HIGH (60–100). These weights are design choices, not calibrated probabilities.

## 5. Invariants, Concurrency & Edge Conditions

The verification engine checks:
- INV-01: Agent PII findings require review.
- INV-02: Speaker attribution remains valid.
- INV-03: Configured and evaluated invariant rules match.
- INV-04: Findings maintain evidence traceability.
- INV-05: Repeated evaluation produces deterministic findings.

Batch processing isolates individual conversation failures so that one invalid transcript does not stop the complete batch. Invalid input, missing fields, and unsupported speaker values are handled through validation.

## 6. Empirical Benchmarks & Performance Metrics

Benchmarks were conducted on a MacBook Air M2 using Python 3.12.10. Synthetic conversations containing two short messages were processed through the audit pipeline, including SQLite persistence.

| Conversations | Average time | Median time | Throughput |
|---:|---:|---:|---:|
| 1,000 | 0.5691 s | 0.5649 s | 1,770.15/s |
| 5,000 | 2.6695 s | 2.6356 s | 1,897.07/s |
| 10,000 | 5.3113 s | 5.3102 s | 1,883.18/s |

All three benchmark batches completed successfully, with zero failures. Throughput is calculated using median batch-processing time.

These synthetic benchmark results do not establish production capacity for 100,000 daily calls. Larger, representative workload testing is required.

## 7. Trade-Off Analysis & Scalability Limits

Regular expressions and deterministic rules provide predictable, fast, and reproducible detection but cannot reliably understand every contextual or semantic safety violation. The current implementation does not use a trained NLP or machine-learning model.

SQLite is suitable for the prototype but may become a bottleneck under high concurrent write workloads. At larger scales, distributed processing, queue-based ingestion, optimized storage, and semantic detection models would be potential improvements. The current benchmarks should not be interpreted as production-scale validation.

## 8. AI Assistance Audit Log

AI assistance was used for understanding requirements, planning the modular architecture, debugging, reviewing implementation logic, and preparing documentation.

One important design issue identified during development was the risk of treating every PII occurrence as a confirmed privacy breach. The implementation was refined to distinguish customer messages from agent messages and to flag agent-side PII for review rather than treating every customer-provided detail as a violation.

All implementation and testing decisions were reviewed during development.
