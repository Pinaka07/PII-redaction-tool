import re
import spacy
from faker import Faker
from docx import Document
import os

# 1. Initialize Tools
fake = Faker()
# Load SpaCy NLP pipeline for context-aware entity recognition
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Downloading SpaCy model 'en_core_web_sm'...")
    from spacy.cli import download
    download("en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

# 2. Configuration based on your folder structure
INPUT_FILE = "sample_input/red_herring_prospectus.docx"
OUTPUT_FILE = "output/redacted_output.docx"

# Unified cache to maintain consistent fake replacements across the document
entity_map = {}

# 3. Robust Regex Patterns for structured PII
PATTERNS = {
    "EMAIL": r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",
    "PHONE": r"(\+?\d{1,3}[-.\s]?)?(\(?\d{3}\)?[-.\s]?)?\d{3}[-.\s]?\d{4}",
    "SSN": r"\b\d{3}-\d{2}-\d{4}\b",
    "CREDIT_CARD": r"\b(?:\d[ -]*?){13,16}\b",
    "IP_ADDRESS": r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b"
}

def get_fake_value(entity_type, original_text):
    """Generates and caches dynamic fake data based on entity type."""
    if original_text in entity_map:
        return entity_map[original_text]
    
    if entity_type == "PERSON":
        replacement = fake.name()
    elif entity_type == "ORG":
        replacement = fake.company()
    elif entity_type in ("GPE", "LOC"): 
        replacement = fake.address().replace('\n', ', ')
    elif entity_type == "EMAIL":
        replacement = fake.company_email() 
    elif entity_type == "PHONE":
        replacement = fake.phone_number()
    elif entity_type == "SSN":
        replacement = fake.ssn()
    elif entity_type == "CREDIT_CARD":
        replacement = fake.credit_card_number()
    elif entity_type == "IP_ADDRESS":
        replacement = fake.ipv4()
    else:
        replacement = "[REDACTED]"
        
    entity_map[original_text] = replacement
    return replacement

def redact_text(text):
    """Redacts a text string using a hybrid Regex + NLP pipeline."""
    if not text.strip():
        return text

    redacted_text = text
    
    # PASS 1: Regex Replacements 
    for pii_type, pattern in PATTERNS.items():
        matches = re.finditer(pattern, redacted_text)
        # Process in reverse to prevent index shifting
        for match in reversed(list(matches)):
            original = match.group()
            fake_val = get_fake_value(pii_type, original)
            start, end = match.span()
            redacted_text = redacted_text[:start] + fake_val + redacted_text[end:]

    # PASS 2: NER Replacements 
    doc = nlp(redacted_text)
    target_labels = {"PERSON", "ORG", "GPE", "LOC"}
    
    # Process entities in reverse to prevent index shifting
    for ent in reversed(doc.ents):
        if ent.label_ in target_labels:
            fake_val = get_fake_value(ent.label_, ent.text)
            redacted_text = redacted_text[:ent.start_char] + fake_val + redacted_text[ent.end_char:]
            
    return redacted_text

def main():
    # Ensure output directory exists
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

    print(f"Loading document: {INPUT_FILE}...")
    try:
        doc = Document(INPUT_FILE)
    except Exception as e:
        print(f"Error loading file. Check if the path exists. Details: {e}")
        return

    print("Redacting standard paragraphs...")
    for paragraph in doc.paragraphs:
        if paragraph.text.strip():
            paragraph.text = redact_text(paragraph.text)
            
    print("Redacting tables...")
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                if cell.text.strip():
                    cell.text = redact_text(cell.text)
                    
    print(f"Saving output to: {OUTPUT_FILE}...")
    doc.save(OUTPUT_FILE)
    print("Redaction complete!")

if __name__ == "__main__":
    main()