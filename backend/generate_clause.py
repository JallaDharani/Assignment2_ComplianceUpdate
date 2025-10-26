# backend/generate_clause.py

# Clause templates for missing clauses
CLAUSE_TEMPLATES = {
    "Data Breach Notification": 
        "The parties shall notify each other and the relevant authorities in the event of any data breach within 72 hours.",
    "Confidentiality": 
        "Both parties agree to maintain confidentiality of all proprietary information and sign a Non-Disclosure Agreement (NDA).",
    "Data Privacy Protection Right": 
        "The Data Subject has the right to access, rectify, erase, restrict processing and data portability of their personal data. Requests shall be processed within 30 days.",
    "Business Associate Agreement": 
        "If a business associate handles protected health information (PHI), both parties shall execute a Business Associate Agreement with required safeguards.",
    "Data Processing Agreement": 
        "A Data Processing Agreement shall define the roles of controller and processor, data processing purposes, categories of personal data, and subprocessors."
}

def suggest_clauses(missing_clauses):
    """
    Return a dictionary of missing clauses with their suggested text.
    """
    suggestions = {}
    for clause in missing_clauses:
        suggestions[clause] = CLAUSE_TEMPLATES.get(clause, "No template available.")
    return suggestions

# Optional test
if __name__ == "__main__":
    missing = ["Data Breach Notification", "Data Privacy Protection Right"]
    print("Suggestions for missing clauses:")
    print(suggest_clauses(missing))
