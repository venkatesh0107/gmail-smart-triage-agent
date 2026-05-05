# Gmail Smart Triage Agent

## What problem does this skill solve?

This skill helps users manage email overload by automatically analyzing incoming emails and organizing them based on importance.

## What it does

The Gmail Smart Triage Agent:

- Reads email content entered by the user
- Classifies the email as Important, Normal, or Spam
- Generates a short summary
- Suggests a suitable reply

## Why I picked this problem

Many people receive too many emails every day. Because of this, important emails can be missed. This project helps users quickly understand which emails need attention.

## How it works

1. The user enters email content.
2. The classifier checks the email for priority keywords.
3. The summarizer creates a short version of the email.
4. The reply generator suggests a response.
5. The final result is displayed in a structured format.

## Technologies used

- Python
- Rule-based classification
- Modular code structure
- Pytest for testing

## Files

- `main.py` - Main application file
- `classifier.py` - Email classification logic
- `summarizer.py` - Summary generation logic
- `reply_generator.py` - Suggested reply logic
- `test_agent.py` - Test cases
- `README.md` - Project documentation

## Hardest part

The hardest part was designing a structured workflow so the email output is clear, useful, and not generic.

## Future improvements

If I had more time, I would improve this project by adding:

- Real Gmail API integration
- Claude/OpenAI API for smarter classification
- A web dashboard
- Automatic email labeling and filtering

## Loom walkthrough script

Hi, I built a Gmail Smart Triage Agent. This project analyzes incoming emails and automatically classifies them as Important, Normal, or Spam. It also generates a short summary and suggests a reply.

I chose this problem because people often get overwhelmed by too many emails and may miss important messages.

In this demo, I run the project from the terminal. I enter sample email content, and the agent returns the category, summary, and suggested reply.

The hardest part was designing a clear workflow for classification, summarization, and reply generation.

If I had more time, I would integrate Gmail API and AI models to make the system more powerful and accurate.
