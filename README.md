# AI Customer Email Assistant

An AI-powered assistant that analyses customer emails and generates professional
reply drafts using Google Gemini and LangChain.

## Setup

```bash
python -m pip install -e .
cp .env.example .env
```

Set your Gemini API key in `.env`:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Optional settings:

```env
LLM_MODEL=gemini-3.1-flash-lite
LLM_MAX_RETRIES=2
LLM_TIMEOUT=60.0
```

## Run the CLI

```bash
email-assistant
```

Or without installing the console script:

```bash
python -m email_assistant.main
```

## Run the API

```bash
email-assistant-api
```

Or:

```bash
uvicorn email_assistant.api.app:app --reload
```

Endpoints:

- `GET /health`
- `POST /api/v1/emails/process`

Example request:

```json
{
  "customer_name": "Aarav Sharma",
  "sender_email": "aarav@example.com",
  "subject": "Charged twice for my order",
  "body": "Hello, I was charged twice for order ORD-2048 yesterday."
}
```

## How it works

1. **Analysis chain** extracts structured `EmailAnalysis` (category, sentiment, urgency, summary, key details).
2. **Reply chain** uses the original email plus the validated analysis to produce `EmailReply` (subject, body, `needs_human_review`).
3. **Service layer** applies deterministic human-review rules (refunds, high urgency, legal/security/payment-dispute keywords) and returns `ProcessedEmailResponse`.
