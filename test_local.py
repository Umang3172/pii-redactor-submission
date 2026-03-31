import os
from agents.pii_redactor.agent import pii_redactor_agent

def main():
    if not os.environ.get("GEMINI_API_KEY"):
        print("Set GEMINI_API_KEY to test.")
        return

    sample_text = (
        "Customer Jane Doe (janedoe123@gmail.com) called on Tuesday. "
        "Her credit card is stored on file, and her phone number is 555-123-4567. "
        "She wants a refund for the blender sent to 123 Main St, Springfield, IL 62701."
    )
    
    print("Testing PII Redactor...")
    print(f"Original: {sample_text}")
    result = pii_redactor_agent.run_live(sample_text)
    print(f"\nResult: {result.message.content}")

if __name__ == "__main__":
    main()
