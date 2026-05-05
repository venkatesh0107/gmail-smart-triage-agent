from main import process_email


def test_important_email():
    result = process_email("Urgent meeting tomorrow about project deadline")
    assert result["Category"] == "Important"


def test_spam_email():
    result = process_email("Congratulations winner! Click here to claim free money")
    assert result["Category"] == "Spam"


def test_normal_email():
    result = process_email("Hi, please share the document when available")
    assert result["Category"] == "Normal"
