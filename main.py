from classifier import classify_email
from summarizer import summarize_email
from reply_generator import generate_reply


def process_email(email_content: str) -> dict:
    """Process email content and return triage result."""
    category = classify_email(email_content)
    summary = summarize_email(email_content)
    suggested_reply = generate_reply(category)

    return {
        "Category": category,
        "Summary": summary,
        "Suggested Reply": suggested_reply,
    }


def main():
    print("Gmail Smart Triage Agent")
    print("Paste your email content below and press Enter:\n")

    email_content = input("Email: ")

    if not email_content.strip():
        print("Please enter valid email content.")
        return

    result = process_email(email_content)

    print("\n--- TRIAGE RESULT ---")
    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
