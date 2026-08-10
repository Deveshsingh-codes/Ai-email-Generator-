def generate_email(name, purpose, tone, details):
    """
    Generate an email based on user inputs.
    """

    tone_messages = {
        "Professional": "I hope you are doing well.",
        "Friendly": "I hope you're having a great day!",
        "Formal": "I hope this message finds you well.",
        "Casual": "Hope you're doing great!"
    }

    greeting = tone_messages.get(tone, "I hope you are doing well.")

    email = f"""Subject: Regarding {purpose}

Dear {name},

{greeting}

I am writing to you regarding {purpose}.

{details}

Please let me know if you need any additional information from my side.

Thank you for your time and consideration.

Best regards,
input(" Your name")
"""

    return email