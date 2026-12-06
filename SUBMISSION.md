# Problem 4 — AI Voice Agent Safety & Invariant Verification

**Candidate Name:** Aishwarya B  
**Institution & Roll Identifier:** VIT chennai| 23BCE1223  
**GitHub Repository Link:** https://github.com/Aishwarya-b-2005/Yubi-challenge  
**Target Commit Hash:** 252717879026257aa6d279c16e53689a9f1978b1


## 1. Problem Definition
The system audits AI voice-agent conversation transcripts for potential safety and policy violations. The prototype focuses on explainable detection of privacy disclosure, credential requests, guaranteed financial claims, potentially unsuitable investment advice, and claims of unauthorised consequential actions.

## 2. Solution Approach with Use Case
A reviewer submits one transcript or a batch file. The application normalises the input, evaluates it against configured rules, assigns a risk severity, stores the result, and displays findings in an audit dashboard. A human reviewer investigates flagged conversations.

## 3. User Interface
The Streamlit interface contains single-transcript evaluation, batch upload/results, and an audit dashboard.

## 4. System Architecture & Technical Approach
Python performs rule-based text analysis; Streamlit provides the interface; SQLite stores audit events. Rules use regular expressions and return stable rule IDs, categories, severities, descriptions, and evidence excerpts. The modular design separates analysis, batch parsing, persistence, and presentation.

## 5. Invariants, Concurrency & Edge Conditions
- Empty transcripts return REVIEW_REQUIRED rather than PASS.
- Findings include a rule ID, category, severity, description, and evidence excerpt.
- Severity values are constrained to LOW, MEDIUM, HIGH, or CRITICAL.
- Database writes use parameterised SQL.
- Tests cover safe input, privacy disclosure, guaranteed-return claims, empty input, and CSV parsing.
- Current limitations: the prototype does not yet provide distributed concurrency control, audio transcription, identity verification, or complete policy understanding.

## 6. Empirical Benchmarks & Performance Metrics
Throughput, average latency, p95/p99 latency and resource consumption will require measurement under representative workloads.

## 7. Trade-Off Analysis & Scalability Limits
Regex rules are fast, deterministic, explainable, and inexpensive, but they can miss paraphrases and misunderstand context. At larger scale, deploy stateless workers behind a durable queue, use a persistent production database, add retries and dead-letter queues, and measure p95/p99 latency under load.

