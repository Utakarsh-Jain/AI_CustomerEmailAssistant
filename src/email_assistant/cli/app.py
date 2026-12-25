from pydantic import ValidationError

from data.sample_emails import SAMPLE_EMAILS
from email_assistant.models.email import IncomingEmail
from email_assistant.models.response import ProcessedEmailResponse
from email_assistant.services.email_service import process_email


def display_menu() -> None:
    print("\n" + "=" * 60)
    print("          AI CUSTOMER EMAIL ASSISTANT")
    print("=" * 60)
    print("1. Select a sample customer email")
    print("2. Enter a custom customer email")
    print("3. Exit")
    print("=" * 60)


def select_sample_email() -> IncomingEmail | None:
    print("\nAVAILABLE SAMPLE EMAILS")
    print("-" * 60)

    for index, email in enumerate(SAMPLE_EMAILS, start=1):
        print(f"{index}. {email.subject}")

    print("0. Back to main menu")

    choice = input("\nSelect an email: ").strip()

    try:
        selected_index = int(choice)
    except ValueError:
        print("Invalid selection. Please enter a number.")
        return None

    if selected_index == 0:
        return None

    if not 1 <= selected_index <= len(SAMPLE_EMAILS):
        print("Invalid sample email selection.")
        return None

    return SAMPLE_EMAILS[selected_index - 1]


def read_email_body() -> str:
    print("\nEnter the email body.")
    print("Type a single '.' on a new line when finished.")

    body_lines: list[str] = []

    while True:
        line = input()

        if line.strip() == ".":
            break

        body_lines.append(line)

    return "\n".join(body_lines).strip()


def get_custom_email() -> IncomingEmail | None:
    print("\nENTER CUSTOMER EMAIL DETAILS")
    print("-" * 60)

    customer_name = input("Customer name (optional): ").strip()
    sender_email = input("Sender email (optional): ").strip()
    subject = input("Email subject: ").strip()
    body = read_email_body()

    try:
        return IncomingEmail(
            customer_name=customer_name or None,
            sender_email=sender_email or None,
            subject=subject,
            body=body,
        )
    except ValidationError as exc:
        print("\nInvalid email details:")
        print(exc)
        return None


def display_result(result: ProcessedEmailResponse) -> None:
    print("\n" + "=" * 60)
    print("             EMAIL ANALYSIS RESULT")
    print("=" * 60)

    analysis = result.analysis

    print(f"Category       : {analysis.category.value}")
    print(f"Sentiment      : {analysis.sentiment.value}")
    print(f"Urgency        : {analysis.urgency.value}")
    print(f"Summary        : {analysis.summary}")

    print("\nKey Details:")

    for detail in analysis.key_details:
        print(f"- {detail}")

    print("\n" + "=" * 60)
    print("             GENERATED REPLY DRAFT")
    print("=" * 60)

    print(f"Subject: {result.reply.subject}")
    print("\nBody:")
    print(result.reply.body)

    print("\n" + "-" * 60)

    if result.reply.needs_human_review:
        print("Human Review: REQUIRED")
    else:
        print("Human Review: NOT REQUIRED")

    print("=" * 60)


def process_customer_email(email: IncomingEmail) -> None:
    print("\nProcessing customer email...")
    print("Connecting to Gemini and generating the response.")

    try:
        result = process_email(email)
        display_result(result)
    except Exception as exc:
        print("\nUnable to process the email.")
        print(f"Error: {exc}")


def run_cli() -> None:
    print("\nWelcome to AI Customer Email Assistant!")

    while True:
        display_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            email = select_sample_email()

            if email is not None:
                process_customer_email(email)

        elif choice == "2":
            email = get_custom_email()

            if email is not None:
                process_customer_email(email)

        elif choice == "3":
            print("\nThank you for using AI Customer Email Assistant!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice. Please select 1, 2 or 3.")
