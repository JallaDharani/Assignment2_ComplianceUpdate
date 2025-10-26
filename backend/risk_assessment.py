# backend/risk_assessment.py

# Improved rule-based risk assessor
# Higher score → higher risk
# Assign weights per clause importance

CLAUSE_WEIGHTS = {
    "Data Breach Notification": 5,
    "Confidentiality": 3,
    "Data Privacy Protection Right": 5,
    "Business Associate Agreement": 4,
    "Data Processing Agreement": 4
    # Add more clauses and weights as needed
}

def compute_risk_score(present_clauses, missing_clauses, regulation):
    """
    Computes a numeric risk score and severity based on missing clauses.
    present_clauses: list of detected clauses
    missing_clauses: list of missing required clauses
    regulation: string ("GDPR" or "HIPAA")
    """
    score = 0

    # Add weight for each missing clause
    for clause in missing_clauses:
        score += CLAUSE_WEIGHTS.get(clause, 2)  # default weight = 2

    # Reduce score slightly for protective clauses already present
    for clause in present_clauses:
        if clause in ["Confidentiality", "Data Processing Agreement"]:
            score -= 0.5

    if score < 0:
        score = 0

    # Determine severity based on thresholds
    if score >= 8:
        severity = "High"
    elif score >= 4:
        severity = "Medium"
    else:
        severity = "Low"

    return {
        "score": score,
        "severity": severity
    }


# Optional test block
if __name__ == "__main__":
    present = ["Confidentiality", "Data Processing Agreement"]
    missing = ["Data Breach Notification", "Data Privacy Protection Right"]
    risk = compute_risk_score(present, missing, "GDPR")
    print("Risk Score:", risk["score"], "| Severity:", risk["severity"])
