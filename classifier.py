"""Email classification module."""

IMPORTANT_KEYWORDS = ["urgent", "important", "deadline", "meeting", "interview", "payment", "invoice", "asap"]
SPAM_KEYWORDS = ["offer", "lottery", "winner", "free money", "discount", "click here", "limited time"]


def classify_email(content: str) -> str:
    """Classify an email as Important, Spam, or Normal using keyword rules."""
    text = content.lower()

    if any(keyword in text for keyword in IMPORTANT_KEYWORDS):
        return "Important"
    if any(keyword in text for keyword in SPAM_KEYWORDS):
        return "Spam"
    return "Normal"
