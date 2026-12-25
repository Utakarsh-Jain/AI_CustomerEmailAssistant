REPLY_GUIDELINES = """
CUSTOMER SUPPORT REPLY GUIDELINES

1. Maintain a polite, professional and friendly tone.
2. Keep replies concise, clear and easy to understand.
3. Address the customer by their name when provided.
4. Acknowledge the customer's frustration when sentiment is negative.
5. Never promise refunds, compensation or specific resolution deadlines.
6. Never claim that an issue has been resolved unless explicitly confirmed.
7. Ask relevant clarification questions when essential information is missing.
8. Use only facts provided in the original email and validated analysis.
9. Never invent order information, payment status or company policies.
10. Do not claim that a ticket has been created or escalated.
11. Use a generic Customer Support Team sign-off.
12. Do not send the email. Only generate a draft.

HUMAN REVIEW REQUIREMENTS

Set needs_human_review to true when:
- The customer requests a refund.
- The email has high urgency.
- The customer reports a significant payment dispute.
- The email involves legal, security or privacy concerns.
- The request requires an authorization or decision from a human.

Otherwise, set needs_human_review to false.
"""
