"""Email summary module."""


def summarize_email(content: str, max_length: int = 120) -> str:
    """Return a short summary of the email content."""
    clean_content = " ".join(content.split())
    if len(clean_content) <= max_length:
        return clean_content
    return clean_content[:max_length].rstrip() + "..."
