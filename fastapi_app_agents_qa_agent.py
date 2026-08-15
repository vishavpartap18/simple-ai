# qa_agent.py
# Lightweight content QA checks

def run_checks(text: str):
    issues = []
    if len(text.split()) < 5:
        issues.append("Content too short")
    # Add other static checks as needed
    return issues