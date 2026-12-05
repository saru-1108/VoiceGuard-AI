# VoiceGuard AI

### AI Voice Agent Safety & Invariant Verification

An automated auditing framework for identifying potential safety violations, privacy risks, and policy-related concerns in AI voice-agent conversations.

**Repository:** https://github.com/saru-1108/VoiceGuard-AI

---

## 1. Overview

VoiceGuard AI analyses AI voice-agent conversation transcripts and generates structured audit reports.

It combines deterministic rule-based detection, invariant verification, heuristic risk scoring, batch processing, SQLite storage, and an interactive Streamlit dashboard.

The goal is to provide a modular and testable framework for identifying potentially unsafe or privacy-sensitive interactions.

## 2. Key Features

- **Transcript validation:** Validates conversation IDs, speakers, and message content.
- **PII detection:** Identifies potential email addresses, phone numbers, and IP addresses. Detected values are masked in audit findings.
- **Safety detection:** Identifies potentially unsafe assistance and misleading claims.
- **Invariant verification:** Checks agent PII handling, speaker attribution, rule execution, evidence traceability, and deterministic results.
- **Risk scoring:** Calculates a heuristic risk score between 0 and 100.
- **Batch processing:** Processes multiple conversations and isolates individual processing failures.
- **SQLite storage:** Stores audit reports for later retrieval.
- **Interactive dashboard:** Displays audit summaries, risk distribution, search results, and individual reports.

## 3. System Architecture

The audit workflow follows this sequence:

1. JSON transcript ingestion
2. Conversation validation
3. PII detection
4. Safety detection
5. Invariant verification
6. Risk scoring and classification
7. Audit report generation
8. SQLite storage
9. Dashboard visualization

### Project structure

```text
VoiceGuard-AI/
│
├── data/
│   └── sample_conversations.json
│
├── src/
│   ├── ingestion/
│   │   └── parser.py
│   │
│   ├── detection/
│   │   ├── pii_detector.py
│   │   └── safety_detector.py
│   │
│   ├── verification/
│   │   └── invariant_engine.py
│   │
│   ├── analysis/
│   │   ├── audit_pipeline.py
│   │   ├── risk_scorer.py
│   │   └── batch_processor.py
│   │
│   ├── storage/
│   │   └── database.py
│   │
│   ├── dashboard/
│   │   └── app.py
│   │
│   └── main.py
│
├── tests/
│   ├── test_invariants.py
│   ├── test_pii.py
│   ├── test_pipeline.py
│   ├── test_pipeline_database.py
│   ├── test_risk_scorer.py
│   ├── test_safety.py
│   └── benchmark_performance.py
│
├── Dockerfile
├── Makefile
├── requirements.txt
└── README.md
```

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core implementation |
| Regular expressions | Rule-based detection |
| SQLite | Audit report storage |
| Streamlit | Interactive dashboard |
| Pytest | Automated testing |
| Docker | Containerization |

## 5. Installation

### Clone the repository

```bash
git clone https://github.com/saru-1108/VoiceGuard-AI.git
cd VoiceGuard-AI
```

### Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

## 6. Running the Application

### Run a sample audit

```bash
make run
```

### Launch the Streamlit dashboard

```bash
make dashboard
```

Alternatively:

```bash
PYTHONPATH=. streamlit run src/dashboard/app.py --server.port 8503
```

Open:

```text
http://localhost:8503
```

### Run automated tests

```bash
python -m pytest -v
```

### Run performance benchmarks

```bash
python -m tests.benchmark_performance
```

The default input file is `data/sample_conversations.json`.

## 7. Risk Scoring

VoiceGuard AI calculates a heuristic risk score using weighted detection signals.

| Detection signal | Weight |
|---|---:|
| Agent PII | 50 |
| Potentially unsafe agent assistance | 40 |
| Potentially misleading claim | 30 |
| Potentially unsafe customer request | 10 |

The final score is capped at 100.

### Risk classification

| Risk category | Score |
|---|---:|
| LOW | 0–29 |
| MEDIUM | 30–59 |
| HIGH | 60–100 |

These weights are design heuristics, not calibrated probabilities or empirically validated risk estimates.

A `REVIEW_REQUIRED` result indicates that a potential issue requires human review; it does not establish that a confirmed policy violation occurred.

## 8. Testing and Validation

The project currently has **37 passing automated tests**.

```text
37 passed in 0.26s
```

Tested areas include:

- Invariant verification
- PII detection and masking
- Safety detection
- Audit pipeline execution
- Database report storage
- Risk scoring and classification
- Conversation context
- Batch failure isolation

Additional manual validation completed:

- Single-conversation JSON upload and audit
- Three-conversation batch audit
- Dashboard search and status filtering
- Database persistence after dashboard restart
- Invalid JSON handling

## 9. Performance Benchmarking

Performance was evaluated using synthetic conversation transcripts with batch sizes of 100, 500, and 1,000 conversations.

Each batch size was tested five times. Median and average processing times were calculated.

### Results

| Batch size | Median processing time | Average processing time | Throughput |
|---:|---:|---:|---:|
| 100 | 0.002351 s | 0.002425 s | 42,532.83 conversations/s |
| 500 | 0.011850 s | 0.011984 s | 42,193.65 conversations/s |
| 1,000 | 0.023814 s | 0.025110 s | 41,992.55 conversations/s |

### Benchmark methodology

- Synthetic conversations were generated for testing.
- Each batch size was executed five times.
- Processing time was measured using Python's `time.perf_counter()`.
- Database writes were disabled during benchmarking to isolate in-memory processing performance.
- Throughput was calculated using batch size divided by median processing time.

**Note:** These measurements represent a local synthetic benchmark, not production throughput. They do not include SQLite write performance, dashboard response time, or real-world audio processing.

## 10. Limitations

- Detection currently relies on predefined deterministic patterns and does not provide complete semantic understanding.
- Findings represent potential concerns and may require human review.
- Risk weights are heuristic and are not calibrated probabilities.
- Performance measurements on synthetic transcripts do not establish production capacity.
- The current implementation is a prototype rather than a production voice-agent monitoring service.
- A passing audit does not guarantee that a conversation is completely safe.

## 11. Future Scope

Potential future enhancements include:

- More advanced contextual and semantic safety detection.
- Expanded PII detection capabilities.
- Configurable safety rules and risk weights.
- Real-time voice-agent conversation monitoring.
- Integration with additional voice-agent platforms.
- More extensive performance and scalability evaluation.

## 12. Project Objective

The objective of VoiceGuard AI is to develop a modular, testable, and reproducible auditing framework that helps identify potential safety and privacy concerns in AI voice-agent conversations.
