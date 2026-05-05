"""Suggested reply generation module."""


def generate_reply(category: str) -> str:
    """Generate a reply suggestion based on email category."""
    replies = {
        "Important": "Thank you for your email. I have noted this as important and will respond shortly.",
        "Spam": "No reply needed. This email looks promotional or spam-like.",
        "Normal": "Thank you for your email. I will check and get back to you if needed.",
    }
    return replies.get(category, "Thank you for your email.")
