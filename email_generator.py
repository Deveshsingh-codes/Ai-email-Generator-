import os
import re

import requests
from dotenv import load_dotenv

load_dotenv()

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")
REQUEST_TIMEOUT = 120


class EmailGeneratorError(Exception):
    """Raised when email generation fails in a user-friendly way."""


def generate_email(recipient_name, sender_name, purpose, tone, details=""):
    """
    Generate an email using a local Ollama LLM.
    Returns a dict with 'subject' and 'body' keys.
    """
    prompt = _build_prompt(recipient_name, sender_name, purpose, tone, details)

    try:
        response = requests.post(
            f"{OLLAMA_BASE_URL}/api/chat",
            json={
                "model": OLLAMA_MODEL,
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "You are a professional email writing assistant. "
                            "Write clear, well-structured emails. "
                            "Always respond using exactly this format:\n\n"
                            "Subject: <email subject line>\n\n"
                            "Body:\n<full email body>"
                        ),
                    },
                    {"role": "user", "content": prompt},
                ],
                "stream": False,
            },
            timeout=REQUEST_TIMEOUT,
        )
    except requests.ConnectionError:
        raise EmailGeneratorError(
            "Could not connect to Ollama. Make sure Ollama is running on your Mac."
        )
    except requests.Timeout:
        raise EmailGeneratorError(
            "The AI model took too long to respond. Please try again."
        )
    except requests.RequestException:
        raise EmailGeneratorError(
            "Something went wrong while contacting the AI service. Please try again."
        )

    if response.status_code != 200:
        raise EmailGeneratorError(
            "The AI service is unavailable. Check that Ollama is running and the model is installed."
        )

    try:
        content = response.json()["message"]["content"]
    except (KeyError, ValueError):
        raise EmailGeneratorError(
            "Received an unexpected response from the AI service. Please try again."
        )

    subject, body = _parse_email_response(content)

    if not subject or not body:
        raise EmailGeneratorError(
            "The AI could not generate a complete email. Please try again."
        )

    return {"subject": subject, "body": body}


def _build_prompt(recipient_name, sender_name, purpose, tone, details):
    details_text = details if details else "No additional details provided."

    return (
        f"Write an email with the following requirements:\n"
        f"- Recipient name: {recipient_name}\n"
        f"- Sender name: {sender_name}\n"
        f"- Purpose: {purpose}\n"
        f"- Tone: {tone}\n"
        f"- Additional details: {details_text}\n\n"
        f"Use the recipient's name in the greeting. "
        f"Sign off with the sender's name. "
        f"Keep the email concise and appropriate for the selected tone."
    )


def _parse_email_response(content):
    """Extract subject and body from the LLM response."""
    content = content.strip()

    subject_match = re.search(
        r"Subject:\s*(.+?)(?:\n\s*\n|\nBody:|\Z)",
        content,
        re.IGNORECASE | re.DOTALL,
    )
    body_match = re.search(r"Body:\s*(.+)", content, re.IGNORECASE | re.DOTALL)

    subject = subject_match.group(1).strip() if subject_match else ""
    body = body_match.group(1).strip() if body_match else ""

    if subject and body:
        return subject, body

    # Fallback: treat first line as subject if format is slightly off
    lines = [line.strip() for line in content.splitlines() if line.strip()]
    if len(lines) >= 2:
        fallback_subject = lines[0]
        if fallback_subject.lower().startswith("subject:"):
            fallback_subject = fallback_subject.split(":", 1)[1].strip()
        fallback_body = "\n".join(lines[1:])
        if fallback_body.lower().startswith("body:"):
            fallback_body = fallback_body.split(":", 1)[1].strip()
        return fallback_subject, fallback_body

    return "", content
