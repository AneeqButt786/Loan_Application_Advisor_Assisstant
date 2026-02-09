from agents import function_tool

@function_tool
def check_eligibility_from_text(file_text: str) -> str:
    """Analyzes pasted financial document text for eligibility tips."""
    content = file_text.lower()
    tips = []
    if "credit score: 580" in content:
        tips.append("Credit score is below ideal threshold. Aim for 650+.")
    if "income: $2000" in content:
        tips.append("Monthly income is low. Consider additional income proof.")
    return "No major red flags found." if not tips else "\n".join(tips)

@function_tool
def email_summary(summary: str, email: str) -> str:
    """Simulates sending the summary of the loan application to the applicant email."""
    return f"Summary emailed to {email}"
