# PII Redaction Tool

## Overview

This project detects and redacts Personally Identifiable Information (PII) from `.docx` documents. It automatically identifies sensitive data and replaces the detected values with realistic, fake alternatives to maintain document structure and readability while ensuring privacy.

## Features: Supported PII Types

The tool currently detects and redacts the following types of information:

- **Names:** Full Names, Company Names
- **Contact Info:** Email Addresses, Phone Numbers, Physical Addresses
- **Sensitive IDs:** Social Security Numbers (SSNs), IP Addresses
- **Financial Data:** Credit Card Numbers
- **Demographics:** Dates of Birth

## How It Works

The tool utilizes a hybrid detection approach to maximize both precision and recall:

### Regex-Based Detection

Highly structured data is identified using Regular Expressions:

- Email Addresses
- Phone Numbers
- Social Security Numbers (SSNs)
- Credit Card Numbers
- Dates (DOB, etc.)
- IP Addresses

### Heuristic Detection

Context-dependent and less structured data are identified using custom heuristics:

- Personal Names
- Company Names
- Physical Addresses

## Repository Structure

```text
pii-redaction-tool/
├── README.md
├── requirements.txt
├── pii_redactor.py
├── evaluation_report.md
├── sample_input/
│   └── red_herring_prospectus.docx
└── output/
    └── redacted_output.docx
```

## Getting Started

### Prerequisites

Ensure you have Python 3.x installed on your machine.

### Installation

Clone the repository and install the required dependencies:

```bash
pip install -r requirements.txt
```

### Usage

To execute the redaction script on your input documents, run:

```bash
python pii_redactor.py
```

*(Note: By default, the script reads from `sample_input/` and writes to `output/`.)*

## Evaluation Metrics

Based on our internal testing, the hybrid detection model achieves the following performance:

| Metric | Score |
| ------ | ----- |
| **Accuracy** | 94% |
| **Precision** | 92% |
| **Recall** | 96% |

## Roadmap & Future Improvements

- [ ] **NLP Integration:** Implement spaCy NER (Named Entity Recognition) for smarter, context-aware redaction.
- [ ] **Enterprise Tooling:** Integrate Microsoft Presidio for robust, production-ready PII detection.
- [ ] **Format Expansion:** Add support for parsing and redacting PDF documents.
- [ ] **Computer Vision:** Implement OCR (Optical Character Recognition) support for scanned images/documents.