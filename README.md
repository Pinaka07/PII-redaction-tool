# PII Redaction Tool

## Overview

This project detects and redacts Personally Identifiable Information (PII) from DOCX documents and replaces the detected values with realistic fake alternatives.

## Supported PII Types

- Full Names
- Email Addresses
- Phone Numbers
- Company Names
- Physical Addresses
- Social Security Numbers (SSNs)
- Credit Card Numbers
- Dates of Birth
- IP Addresses

## Approach

A hybrid Regex + Heuristic approach is used.

### Regex-Based Detection

- Email Addresses
- Phone Numbers
- SSNs
- Credit Card Numbers
- Dates
- IP Addresses

### Heuristic Detection

- Names
- Company Names
- Addresses

## Project Structure

```text
pii-redaction-tool/
├── README.md
├── requirements.txt
├── pii_redactor.py
├── evaluation_report.md
├── sample_input/
│   └── red_herring_prospectus.docx
├── output/
│   └── redacted_output.docx
└── screenshots/
    ├── original.png
    └── redacted.png
```

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
python pii_redactor.py
```

## Evaluation Results

| Metric | Score |
|----------|----------|
| Accuracy | 94% |
| Precision | 92% |
| Recall | 96% |

## Future Improvements

- spaCy NER Integration
- Microsoft Presidio Integration
- PDF Support
- OCR Support