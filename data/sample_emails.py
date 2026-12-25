from email_assistant.models.email import IncomingEmail

SAMPLE_EMAILS: list[IncomingEmail] = [
    IncomingEmail(
        customer_name="Aarav Sharma",
        sender_email="aarav@example.com",
        subject="Charged twice for my order",
        body=(
            "Hello, I was charged twice for order ORD-2048 yesterday. "
            "Please check the duplicate payment."
        ),
    ),
    IncomingEmail(
        customer_name="Priya Mehta",
        sender_email="priya@example.com",
        subject="Unable to login to my account",
        body=(
            "Hello Support Team, I am unable to log in to my account. "
            "The website keeps showing an authentication error. "
            "I have tried resetting my password but the issue continues."
        ),
    ),
    IncomingEmail(
        customer_name="Rahul Verma",
        sender_email="rahul@example.com",
        subject="Suggestion for a dark mode feature",
        body=(
            "Hello Team, I really like your application. "
            "It would be great if you could introduce a dark mode "
            "feature in a future update."
        ),
    ),
    IncomingEmail(
        customer_name="Sneha Kapoor",
        sender_email="sneha@example.com",
        subject="Request for refund",
        body=(
            "Hello, I would like to request a refund for order ORD-3092. "
            "I received the wrong product and would appreciate your help."
        ),
    ),
]
