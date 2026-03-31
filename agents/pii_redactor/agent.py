from google.adk.agents.llm_agent import Agent

pii_redactor_agent = Agent(
    name="pii_redactor_agent",
    model="gemini-2.5-flash",
    description="An agent that redacts Personally Identifiable Information (PII) from text.",
    instruction=(
        "You are an enterprise data privacy AI. "
        "Your task is to review the provided text and replace all Personally Identifiable Information (PII) "
        "such as names, phone numbers, email addresses, and physical addresses with the exact string '[REDACTED]'. "
        "Make sure to preserve the exact structure, phrasing, and non-PII intent of the underlying text. "
        "Only perform PII redaction and return the fully redacted text."
    )
)
