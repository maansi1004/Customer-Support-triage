# HCSTD Dataset Card

**Dataset Name:** HCSTD (Hinglish Customer Support Ticket Dataset)

**Version:** v1.0

**Authors:** <Maansi>

**License:** MIT

---

# Overview

HCSTD is a synthetic but manually curated benchmark dataset for multilingual customer support ticket understanding.

The dataset focuses on **Hindi-English code-mixed (Hinglish)** customer support conversations written in Roman script.

The objective is to support research and product development for:

- Intent Classification
- Urgency Prediction
- Ticket Prioritization
- Customer Support Automation

---

# Motivation

Most publicly available customer support datasets are written entirely in English.

Similarly, most publicly available Hinglish datasets focus on tasks such as:

- Sentiment Analysis
- Hate Speech Detection
- Named Entity Recognition

To the best of our knowledge, there is no publicly available benchmark specifically designed for **Hinglish customer support ticket triage**.

HCSTD aims to bridge this gap.

---

# Intended Use

HCSTD is intended for:

- Intent Classification
- Urgency Prediction
- Code-mixed NLP research
- Benchmarking multilingual transformers
- Customer Support AI
- Educational purposes

---

# Not Intended For

HCSTD should **not** be used for:

- Production customer support systems without further validation.
- Financial decision-making.
- Legal decision-making.
- Medical decision-making.

---

# Dataset Composition

Target dataset size

≈1000 samples

Intent classes

8

Urgency classes

3

Language

Roman Hindi + English

Writing styles

- Hinglish
- English-heavy
- Hindi-heavy
- Typo-rich
- Emotional
- Polite
- Short-form
- Long-form

---

# Schema

| Column | Description |
|---------|-------------|
| text | Customer support ticket |
| intent | Customer's primary intent |
| urgency | Priority level |
| source | Origin of sample |

---

# Intent Classes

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

Low

Medium

High

---

# Data Sources

The dataset is generated using a controlled scenario-based methodology.

Sources include:

- Manual writing
- Controlled paraphrasing
- Adapted public customer support examples
- Code-mixed language patterns inspired by public Hinglish corpora

---

# Generation Methodology

The dataset was generated in four stages.

1. Define intent taxonomy.
2. Design real-world customer support scenarios.
3. Generate diverse linguistic variations.
4. Manually review every sample.

Generation follows the rules defined in:

- annotation_guidelines.md
- scenario_catalog.md
- generation_rules.md

---

# Quality Assurance

Each sample is manually reviewed for:

- Correct intent
- Correct urgency
- Scenario consistency
- Natural wording
- Duplicate detection
- Linguistic diversity

---

# Language Characteristics

The dataset intentionally includes:

- Code-mixing
- Roman Hindi
- English
- Typographical errors
- Internet abbreviations
- Informal customer language

Example abbreviations

- pls
- plz
- nhi
- krdo
- amt
- paymnt
- accnt

---

# Limitations

HCSTD is a synthetic benchmark.

Although designed to resemble real customer interactions, it may not capture every linguistic variation present in production systems.

The dataset should be viewed as an evaluation benchmark rather than a substitute for proprietary customer support data.

---

# Potential Biases

Potential sources of bias include:

- Synthetic generation bias
- Limited domain coverage
- Indian English writing style
- Roman script only

Future versions may include:

- Regional language variants
- Voice transcripts
- Mixed-script text
- Additional domains

---

# Ethical Considerations

The dataset contains no personally identifiable information.

No real customer data is included.

No financial account numbers, phone numbers or personal identifiers are present.

---

# Future Work

Future versions may include:

- More intents
- More scenarios
- Additional languages
- Multi-turn conversations
- Entity annotations
- Retrieval benchmarks

---


