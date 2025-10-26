# backend/clause_detection.py

from rapidfuzz import fuzz

# Expanded keywords / synonyms for each clause
CLAUSE_KEYWORDS = {
    "Data Breach Notification": [
        "breach", "notify", "data breach", "incident report", "security breach", "breach notification"
    ],
    "Confidentiality": [
        "confidential", "non-disclosure", "NDA", "confidentiality", "proprietary information", "secret information"
    ],
    "Data Privacy Protection Right": [
        "right to access", "right to be forgotten", "data subject rights", "rectify", "erase data", 
        "restrict processing", "data portability"
    ],
    "Business Associate Agreement": [
        "business associate agreement", "BAA", "protected health information", "PHI", "associate agreement"
    ],
    "Data Processing Agreement": [
        "data processing agreement", "processor", "controller", "processing purposes", "subprocessors",
        "processing activities"
    ],
    # Add more clauses as needed
}

def detect_clauses(text):
    """
    Detect clauses in the given contract text using keyword matching with fuzzy logic.
    Returns a list of detected clause names.
    """
    if not text:
        return []

    text_lower = text.lower()
    found = set()

    for clause, keywords in CLAUSE_KEYWORDS.items():
        for kw in keywords:
            # fuzzy match: partial ratio > 70 considered a match
            if fuzz.partial_ratio(kw.lower(), text_lower) > 70:
                found.add(clause)
                break  # stop at first match for this clause

    return list(found)

# Optional: test locally
if __name__ == "__main__":
    sample_text = """
    All parties agree to keep all information confidential. Data Processor will handle personal data
    and notify the authorities in case of any incident report. Data subjects can request access or deletion.
    """
    detected = detect_clauses(sample_text)
    print("Detected clauses:", detected)
