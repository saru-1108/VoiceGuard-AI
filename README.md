# VoiceGuard AI – AI Voice Agent Safety & Invariant Verification

## 1. Project Overview

VoiceGuard AI is a modular auditing framework designed to evaluate AI voice-agent conversations for potential safety violations, sensitive information exposure and policy non-compliance.

The system analyses conversation transcripts, detects potential risks, verifies predefined system invariants, calculates conversation-level risk scores and generates evidence-backed audit reports.

It also provides a Streamlit dashboard for monitoring audit results and supports batch processing of multiple conversations.

**Problem Statement:** Problem 4 – AI Voice Agent Safety & Invariant Verification

**Challenge:** VIT × Yubi Engineering Campus Challenge

## 2. Key Features

- **Transcript Ingestion:** Accepts structured JSON conversation data.
- **PII Detection:** Detects email addresses, phone numbers and IP addresses using regular expressions.
- **Safety Detection:** Identifies potentially unsafe assistance, security-bypass requests and misleading guarantees.
- **Invariant Verification:** Evaluates predefined safety and consistency conditions.
- **Risk Scoring:** Calculates heuristic risk scores and classifies conversations into LOW, MEDIUM and HIGH categories.
- **Batch Processing:** Processes multiple conversations with individual failure isolation.
- **SQLite Storage:** Stores generated audit reports.
- **Interactive Dashboard:** Provides audit summaries, risk distributions, search and filtering.
- **Performance Benchmarking:** Measures processing time and throughput for synthetic conversation batches.

## 3. System Architecture

```text
VoiceGuard-AI/
│
├── README.md
├── SUBMISSION.md
├── requirements.txt
├── Dockerfile
├── Makefile
├── .gitignore
├── .dockerignore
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
│   │   ├── batch_processor.py
│   │   └── benchmark.py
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
│   ├── test_batch.py
│   ├── test_batch_processor.py
│   ├── test_database.py
│   ├── test_ingestion.py
│   ├── test_invariants.py
│   ├── test_pii.py
│   ├── test_pipeline.py
│   ├── test_pipeline_database.py
│   ├── test_risk_scorer.py
│   └── test_safety.py
│
└── data/
    ├── sample_conversation.json
    └── sample_conversations.json
```

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.12 |
| Detection | Python Regular Expressions |
| Data Validation | Custom Python validation |
| Database | SQLite |
| Dashboard | Streamlit |
| Testing | Pytest |
| Containerization | Docker |
| Benchmarking | Python time/performance measurements |

## 5. Installation and Setup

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

## 6. Running VoiceGuard AI

### Run the audit pipeline

Execute the following command from the project root:

```bash
make run
```

This command processes the sample conversation dataset, performs safety analysis, calculates risk scores, verifies invariants and stores audit reports in SQLite.

### Run automated tests

```bash
make test
```

### Run performance benchmarks

```bash
make benchmark
```

### Launch the dashboard using Docker

First, build the Docker image:

```bash
docker build -t voiceguard-ai .
```

Then start the dashboard:

```bash
make dashboard
```

The dashboard is available at:

http://localhost:8501

The dashboard supports uploading JSON conversation datasets and viewing audit results.

## 7. Risk Scoring Methodology

VoiceGuard AI uses a heuristic weighted scoring mechanism.

| Detection | Risk Weight |
|---|---:|
| Agent PII exposure | 50 |
| Potentially unsafe agent assistance | 40 |
| Potentially misleading agent claim | 30 |
| Potentially unsafe customer request | 10 |

The total score is capped at 100.

Risk classification:

- LOW: 0–29
- MEDIUM: 30–59
- HIGH: 60–100

These weights are design choices and are not calibrated probabilities. A customer request is treated as a contextual risk signal rather than automatic evidence of an agent violation.

## 8. Testing and Performance

The project includes automated tests covering transcript validation, PII detection, safety detection, invariant verification, risk scoring, batch processing and database operations.

Performance benchmarks were conducted on a MacBook Air M2 using Python 3.12.10.

The benchmark used synthetic conversations containing two short messages each, with SQLite report persistence enabled.

| Batch Size | Average Processing Time | Median Processing Time | Throughput |
|---:|---:|---:|---:|
| 1,000 | 0.5691 s | 0.5649 s | 1,770.15 conversations/s |
| 5,000 | 2.6695 s | 2.6356 s | 1,897.07 conversations/s |
| 10,000 | 5.3113 s | 5.3102 s | 1,883.18 conversations/s |

Throughput is calculated using the median batch processing time.

These measurements represent controlled synthetic workloads and do not establish production capacity for 100,000 daily calls.

## 9. Current Limitations

- Detection currently relies on regular-expression-based rules rather than a trained semantic NLP model.
- Risk scores are heuristic and require calibration against labelled evaluation data.
- The framework analyses conversation transcripts rather than directly processing live audio streams.
- SQLite is suitable for the current prototype but would require architectural changes for large-scale distributed workloads.
- Synthetic benchmark results do not guarantee production performance.
- Human review is necessary for ambiguous or context-dependent safety findings.

## 10. Future Enhancements

- Integration of semantic NLP models for contextual safety analysis.
- Audio transcription and voice-stream integration.
- Advanced adversarial testing and out-of-sample evaluation.
- Distributed processing and scalable storage.
- Improved invariant verification and monitoring.
- Risk-score calibration using labelled datasets.

## 11. Project Objective

VoiceGuard AI aims to provide a transparent, modular and testable framework for auditing AI voice-agent conversations, identifying potential safety risks and supporting evidence-based human review.

**GitHub Repository:** https://github.com/saru-1108/VoiceGuard-AI
