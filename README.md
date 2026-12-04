# VoiceGuard AI
### AI Voice Agent Safety & Invariant Verification

## 1. Overview

VoiceGuard AI is an automated auditing framework designed to analyse AI voice-agent conversation transcripts and identify potential safety violations, privacy risks, and policy-related concerns.

The system combines deterministic rule-based detection, invariant verification, risk scoring, batch processing, and an interactive monitoring dashboard.

## 2. Key Features

- **Transcript validation:** Validates conversation IDs, speakers, and message content.
- **PII detection:** Identifies potential email addresses, phone numbers, and IP addresses. Detected values are masked in audit findings.
- **Safety detection:** Identifies potential security bypass assistance and misleading financial guarantees.
- **Invariant verification:** Checks speaker attribution, evidence traceability, rule execution, agent PII handling, and deterministic results.
- **Risk scoring:** Calculates a heuristic risk score between 0 and 100.
- **Batch processing:** Processes multiple conversations and isolates individual processing failures.
- **SQLite storage:** Stores audit reports for later retrieval.
- **Streamlit dashboard:** Displays audit summaries, risk distribution, and individual reports.

## 3. Architecture

The project is organised into modular components:

- `src/ingestion/` – Transcript validation
- `src/detection/` – PII and safety detection
- `src/verification/` – Invariant verification
- `src/analysis/` – Audit pipeline, risk scoring, batch processing, and benchmarking
- `src/storage/` – SQLite database operations
- `src/dashboard/` – Streamlit monitoring dashboard
- `src/main.py` – Command-line execution entry point
- `tests/` – Automated tests
- `data/` – Sample input datasets and local database storage

## 4. Technology Stack

- Python 3.12
- Regular expressions
- SQLite
- Streamlit
- Pytest

## 5. Installation

Clone the repository:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd VoiceGuard-AI
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 6. Running the Application

Run the sample audit:

```bash
make run
```

Launch the monitoring dashboard:

```bash
make dashboard
```

Run automated tests:

```bash
make test
```

Run performance benchmarks:

```bash
make benchmark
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

The score is capped at 100.

Risk categories:

- LOW: 0–29
- MEDIUM: 30–59
- HIGH: 60–100

These weights are design heuristics, not calibrated probabilities or empirically validated risk estimates.

## 8. Testing

The project currently has 37 passing automated tests covering the implemented components.

Run:

```bash
python -m pytest -v
```

## 9. Limitations

- Detection currently relies on predefined deterministic patterns and does not provide complete semantic understanding.
- Findings represent potential concerns and may require human review.
- Risk weights are heuristic.
- Performance measurements on synthetic transcripts do not establish production capacity for 100,000 daily calls.
- The current implementation is a prototype rather than a production voice-agent monitoring service.

## 10. Project Objective

The objective is to develop a modular, testable, and reproducible auditing framework for identifying safety and privacy concerns in AI voice-agent conversations.
