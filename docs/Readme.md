# HCSTD: Hinglish Customer Support Ticket Dataset

> A benchmark dataset for multilingual customer support ticket triage in Hinglish (Hindi-English code-mixed, Roman script).

---

## Overview

HCSTD is a manually curated synthetic benchmark designed to evaluate AI systems that classify and prioritize customer support tickets written in Hinglish.

Unlike existing Hinglish datasets that focus on sentiment analysis, hate speech, or named entity recognition, HCSTD targets a real product problem:

- Intent Classification
- Urgency Prediction
- Customer Support Ticket Routing

The dataset emulates conversations typically seen on Indian platforms such as:

- Zomato
- Swiggy
- Blinkit
- Amazon
- Flipkart
- PhonePe
- Paytm
- Razorpay

---

# Motivation

Customer support systems in India frequently receive code-mixed queries such as

> payment fail hogya paisa cut gya

> refund kab milega

> order nhi mila

Most publicly available customer support datasets are entirely in English, while publicly available Hinglish datasets focus on unrelated NLP tasks.

HCSTD bridges this gap by providing a benchmark specifically designed for multilingual customer support automation.

---

# Tasks

The dataset supports the following tasks.

## Primary

Intent Classification

## Secondary

Urgency Prediction

## Future Extensions

- Entity Extraction
- Response Recommendation
- Ticket Summarization
- Retrieval-Augmented Customer Support

---

# Dataset Statistics

| Property | Value |
|----------|------|
| Version | v1.0 |
| Samples | ~1000 |
| Intent Classes | 8 |
| Urgency Classes | 3 |
| Scenarios | ~78 |
| Language | Hinglish (Roman Script) |
| Average Length | 8–12 words |

---

# Intent Labels

- Payment Failure
- Refund
- Order Issue
- Cancellation
- Complaint
- Technical Issue
- Account Issue
- General Query

---

# Urgency Labels

- Low
- Medium
- High

---

# Dataset Structure

```
HCSTD/

docs/
annotation_guidelines.md
scenario_catalog.md
generation_rules.md
annotation_decision_log.md
data_card.md

data/
raw/
processed/

preprocessing/
normalization.json
abbreviations.json
typo_dictionary.json

README.md
```

---

# Schema

| Column | Description |
|---------|-------------|
| text | Customer support ticket |
| intent | Intent label |
| urgency | Priority level |
| source | Sample origin |

Example

| text | intent | urgency | source |
|------|--------|----------|--------|
| payment fail hogya paisa cut gya | Payment Failure | High | manual |

---

# Generation Methodology

Dataset generation follows a structured pipeline.

Scenario Design

↓

Writing Style Expansion

↓

Language Mixing

↓

Typographical Variation

↓

Manual Review

↓

Quality Validation

Every sample follows the rules defined in the documentation under `/docs`.

---

# Repository Structure

```
HCSTD/

docs/

data/

preprocessing/

notebooks/

src/
```

---

# Example Tickets

| Text | Intent | Urgency |
|------|---------|----------|
| payment fail hogya paisa cut gya | Payment Failure | High |
| refund kab milega | Refund | Medium |
| order late hai | Order Issue | Medium |
| delivery boy rude tha | Complaint | Medium |
| app crash ho rahi hai | Technical Issue | High |
| OTP nahi aa raha | Account Issue | High |
| COD available hai kya | General Query | Low |

---

# Intended Use

Suitable for

- NLP research
- Intent Classification
- Multilingual Transformers
- Customer Support Automation
- Educational Projects
- Benchmarking

---

# Not Intended For

The dataset should not be used directly in production without additional validation on real customer support data.

---

# License

MIT License

---

# Citation

If you use HCSTD, please cite:

HCSTD: Hinglish Customer Support Ticket Dataset v1.0

<Your Name>

2026

---

# Future Work

Future releases may include

- Multi-turn conversations
- Named entities
- Voice transcripts
- Additional Indian languages
- Real-world validation benchmark
- Human evaluation

---

# Contact

For issues or suggestions, open a GitHub issue or contact the repository maintainer.