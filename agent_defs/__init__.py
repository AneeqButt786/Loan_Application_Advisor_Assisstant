from agents import Agent
from services.tools import check_eligibility_from_text, email_summary

loan_agent = Agent(
    name="LoanCoach",
    instructions="You are an AI loan advisor. Analyze documents (as pasted text), suggest eligibility improvements, and send email summaries upon request.",
    model="gpt-4o-mini",
    tools=[check_eligibility_from_text, email_summary],
)
