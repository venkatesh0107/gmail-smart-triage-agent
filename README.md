# Gmail Smart Triage Agent

A simple AI-style email triage agent that analyzes email text, classifies priority, creates a short summary, and suggests a reply.

## Features

- Classifies emails as Important, Normal, or Spam
- Generates a short email summary
- Suggests a reply based on category
- Includes test cases
- Easy to run from terminal

## Project Structure

```text
gmail-smart-triage-agent/
├── main.py
├── classifier.py
├── summarizer.py
├── reply_generator.py
├── test_agent.py
├── requirements.txt
├── README.md
└── SKILL.md
```

## How to Run

```bash
pip install -r requirements.txt
python main.py
```

## Example Input

```text
This is urgent. We have a meeting tomorrow about the project deadline.
```

## Example Output

```text
Category: Important
Summary: This is urgent. We have a meeting tomorrow about the project deadline.
Suggested Reply: Thank you for your email. I have noted this as important and will respond shortly.
```

## Run Tests

```bash
pytest
```

## Future Improvements

- Gmail API integration
- Claude/OpenAI API integration
- Web dashboard
- Automatic email labeling
- Better natural language summarization
