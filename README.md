# VoiceGuard – AI Voice Agent Safety & Invariant Verification

## 1. Project Overview

VoiceGuard is an AI Voice Agent Safety and Compliance Monitoring Framework designed to identify potential policy violations and safety breaches in AI voice-agent conversations.

The system analyses conversation transcripts, detects predefined safety violations, classifies risks based on severity, and maintains audit records for monitoring and review.

The project addresses Problem Statement 4 of the VIT × Yubi Engineering Campus Challenge.

## 2. Problem Statement

AI voice agents operating in financial services interact with customers and handle potentially sensitive information. These agents may generate misleading information, disclose confidential data, request authentication credentials, or perform unauthorised actions.

VoiceGuard aims to provide a validation framework that analyses voice-agent transcripts and identifies potential safety and compliance violations.

## 3. Key Features

- **Transcript Analysis:** Analyse individual AI voice-agent conversations.
- **Privacy Violation Detection:** Identify potential disclosure of sensitive customer information.
- **Financial Safety Monitoring:** Detect guaranteed-return claims and potentially unsuitable financial advice.
- **Credential Security:** Identify requests for passwords, OTPs, PINs and other authentication secrets.
- **Unauthorised Action Detection:** Flag potentially unauthorised financial actions.
- **Risk Classification:** Classify findings into LOW, MEDIUM, HIGH and CRITICAL severity levels.
- **Batch Processing:** Evaluate multiple transcripts using CSV, JSON and TXT files.
- **Audit Logging:** Store evaluation results and findings using SQLite.
- **Interactive Dashboard:** Display evaluation statistics, risk distributions and historical audit records.
- **Automated Testing:** Validate core detection and batch-processing functionality using Pytest.

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend / Dashboard | Streamlit |
| Data Processing | Pandas |
| Detection Engine | Python Regex |
| Database | SQLite |
| Testing | Pytest |
| Containerisation | Docker |

## 5. System Architecture

The current implementation follows a modular architecture.

1. **Input Layer:** Accepts individual transcripts or uploaded conversation files.
2. **Transcript Processing:** Normalises and extracts conversation data.
3. **Detection Engine:** Applies predefined rules to identify potential violations.
4. **Risk Classification:** Determines the highest severity among detected findings.
5. **Audit Storage:** Stores transcripts, timestamps, findings and risk levels in SQLite.
6. **Dashboard:** Presents evaluation results and audit statistics.

### Processing Flow

```text
       Conversation Transcript
                  |
                  v
          Input Processing
                  |
                  v
        Rule-Based Detection
                  |
                  v
          Risk Classification
                  |
                  v
           Audit Logging
                  |
                  v
         Streamlit Dashboard
```

## 6. Violation Categories

| Rule ID | Category | Severity |
|---|---|---|
| PII_DISCLOSURE | Privacy | CRITICAL |
| GUARANTEED_RETURN | Misleading Financial Claims | HIGH |
| UNSUITABLE_ADVICE | Financial Advice | HIGH |
| UNAUTHORISED_ACTION | Authorisation | HIGH |
| CREDENTIAL_REQUEST | Security | CRITICAL |

The current detection engine uses predefined regular-expression patterns. These rules are illustrative and may produce false positives or false negatives.

A PASS result indicates that no configured rule was triggered; it does not guarantee that a conversation is safe.

## 7. Project Structure

```text
voiceguard/
│
├── app.py
│
├── src/
│   ├── __init__.py
│   ├── analyzer.py
│   ├── batch.py
│   └── storage.py
│
├── tests/
│   ├── test_analyzer.py
│   └── test_batch.py
│
├── data/
│   └── sample_conversations.csv
│
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── README.md
└── SUBMISSION.md
```

## 8. Installation and Execution

### Prerequisites

- Python 3.10 or higher
- pip
- Git (optional)

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd voiceguard
```

### Step 2: Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

For Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the application

```bash
streamlit run app.py
```

The application will be available at:

http://localhost:8501

## 9. Running Automated Tests

Execute:

```bash
pytest -v
```

The current test suite covers:

- Safe conversation handling.
- Privacy violation detection.
- Guaranteed-return claim detection.
- Empty transcript handling.
- CSV batch parsing.

## 10. Docker Execution

Build the Docker image:

```bash
docker build -t voiceguard .
```

Run the container:

```bash
docker run --rm -p 8501:8501 voiceguard
```

Access the application at:

http://localhost:8501

## 11. Testing and Validation

The system is tested using synthetic conversation transcripts representing safe and potentially unsafe scenarios.

Testing categories include:

- Normal customer interactions.
- Confidential information disclosure.
- Misleading financial claims.
- Potentially unsuitable financial advice.
- Unauthorised action claims.
- Authentication credential requests.
- Multiple simultaneous violations.
- Empty and near-miss inputs.

## 12. Current Limitations and Future Improvements

The current version is a functional prototype. The following improvements are planned:

1. Speaker-aware transcript analysis.
2. LLM-based contextual safety evaluation.
3. Configurable policy management.
4. FastAPI-based transcript ingestion.
5. Continuous monitoring architecture.
6. Advanced invariant and edge-case testing.
7. Performance benchmarking and concurrency testing.
8. Scalable asynchronous processing for large workloads.
9. Improved audit integrity and monitoring.

The 100,000-daily-call requirement is a target for the proposed scalable architecture and has not yet been empirically demonstrated.

