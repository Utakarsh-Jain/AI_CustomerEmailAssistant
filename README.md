# AI Customer Email Assistant

An AI-powered customer support email assistant built using Python, LangChain, Gemini Flash and FastAPI.

The application analyses incoming customer emails, identifies their category, sentiment and urgency, extracts key details, and generates professional reply drafts.

It supports both a command-line interface (CLI) and REST API.

## Features

- **Email Classification:** Categorises emails into billing, technical issues, refund requests, feature requests and general inquiries.
- **Sentiment Analysis:** Identifies positive, neutral and negative customer sentiment.
- **Urgency Detection:** Classifies emails as low, medium or high urgency.
- **Information Extraction:** Generates a concise summary and extracts important details.
- **AI Reply Generation:** Creates professional and context-aware customer reply drafts.
- **Human Review Detection:** Flags emails that require human attention.
- **Structured Output:** Uses Pydantic models to validate LLM responses.
- **Retry Mechanism:** Retries invalid structured output once with validation feedback.
- **CLI Support:** Processes sample emails and custom customer emails.
- **REST API:** Exposes email processing and health-check endpoints.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Core application |
| Gemini Flash | Large Language Model |
| LangChain | Prompt templates and chain composition |
| LangChain Google GenAI | Gemini API integration |
| Pydantic | Data validation and structured output |
| FastAPI | REST API development |
| Uvicorn | ASGI server |
| Black | Code formatting |
| Ruff | Linting and import validation |
| Mypy | Static type checking |

## Project Architecture

```text
                   Customer Email
                         |
                         v
                Input Validation
                    (Pydantic)
                         |
                         v
                 Analysis Chain
                         |
                    Gemini LLM
                         |
                         v
                Analysis Validation
                         |
                         v
                 Reply Generation
                      Chain
                         |
                    Gemini LLM
                         |
                         v
                  Reply Validation
                         |
                         v
                Human Review Rules
                         |
                         v
              Processed Email Response
                    /          \
                   /            \
                  v              v
                 CLI          FastAPI
                Output       REST Response
```

## Project Structure

```text
AI_CustomerEmailAssistant/
|
|-- src/
|   |-- email_assistant/
|       |-- __init__.py
|       |-- main.py
|       |-- config.py
|       |
|       |-- models/
|       |   |-- __init__.py
|       |   |-- email.py
|       |   |-- analysis.py
|       |   |-- reply.py
|       |   |-- response.py
|       |
|       |-- prompts/
|       |   |-- analysis_prompt.py
|       |   |-- reply_prompt.py
|       |
|       |-- chains/
|       |   |-- __init__.py
|       |   |-- analysis_chain.py
|       |   |-- reply_chain.py
|       |   |-- retry.py
|       |
|       |-- services/
|       |   |-- __init__.py
|       |   |-- email_service.py
|       |
|       |-- llm/
|       |   |-- __init__.py
|       |   |-- provider.py
|       |
|       |-- cli/
|       |   |-- __init__.py
|       |   |-- app.py
|       |
|       |-- api/
|           |-- __init__.py
|           |-- app.py
|           |-- routes.py
|           |-- schemas.py
|
|-- data/
|   |-- __init__.py
|   |-- sample_emails.py
|
|-- guidelines/
|   |-- __init__.py
|   |-- reply_guidelines.py
|
|-- .env.example
|-- .gitignore
|-- pyproject.toml
|-- README.md
```

## Prerequisites

- Python 3.11 or higher
- Google Gemini API key
- Internet connection

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd AI_CustomerEmailAssistant
```

### 2. Create a Virtual Environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

### 4. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a reference.

```env
GEMINI_API_KEY=your_gemini_api_key
LLM_MODEL=gemini-3.6-flash
LLM_MAX_RETRIES=2
```

Generate your Gemini API key through Google AI Studio:

https://aistudio.google.com/

Never commit your actual `.env` file or expose your API key.

## Running the Application

### Command-Line Interface

Run from the project root:

```powershell
$env:PYTHONPATH = "src"
python -m email_assistant.main
```

The CLI provides the following options:

1. Select a predefined sample customer email.
2. Enter a custom customer email.
3. Exit the application.

After processing an email, the application displays its analysis and generated reply draft.

Multiple emails can be processed during the same CLI session.

### FastAPI Server

Start the API server:

```powershell
$env:PYTHONPATH = "src"
python -m uvicorn email_assistant.api.app:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

### 1. Health Check

**Endpoint:** `GET /health`

Checks whether the application API is running.

Example response:

```json
{
  "status": "healthy",
  "version": "0.1.0"
}
```

### 2. Process Customer Email

**Endpoint:** `POST /api/v1/emails/process`

Accepts a customer email, analyses it and generates a reply draft.

Example request:

```json
{
  "customer_name": "Aarav Sharma",
  "sender_email": "aarav@example.com",
  "subject": "Charged twice for my order",
  "body": "I was charged twice for order ORD-2048. Please check the duplicate payment."
}
```

Example response structure:

```json
{
  "email": {
    "customer_name": "Aarav Sharma",
    "sender_email": "aarav@example.com",
    "subject": "Charged twice for my order",
    "body": "I was charged twice for order ORD-2048. Please check the duplicate payment."
  },
  "analysis": {
    "category": "billing",
    "sentiment": "neutral",
    "urgency": "medium",
    "summary": "The customer reports a duplicate payment.",
    "key_details": [
      "Order ID: ORD-2048"
    ]
  },
  "reply": {
    "subject": "Re: Charged twice for my order",
    "body": "Hello Aarav Sharma...",
    "needs_human_review": true
  }
}
```

The actual analysis and generated reply depend on the LLM response.

## Validation and Retry Mechanism

Every LLM response is parsed and validated using Pydantic models.

When the generated output is invalid:

1. The validation error is captured.
2. The previous LLM chain is invoked again with validation feedback.
3. The second response is validated.
4. If validation fails again, a clear application error is raised.

The application allows one additional validation attempt per chain call.

## Human Review Rules

The application flags emails for human review when:

- The customer requests a refund.
- The email has high urgency.
- A significant payment dispute is detected.
- Legal, security or privacy concerns are identified.

The application's deterministic human-review rules supplement the LLM-generated review decision.

## Code Quality

The project uses Black, Ruff and Mypy for code quality and static analysis.

Run the checks from the project root:

```powershell
black .
ruff check .
mypy src
```

## Configuration

The following environment variables are supported:

| Variable | Description |
|---|---|
| `GEMINI_API_KEY` | Gemini API authentication key |
| `LLM_MODEL` | Gemini model identifier |
| `LLM_MAX_RETRIES` | LLM provider retry configuration |

## Limitations

- The application generates reply drafts but does not send emails.
- Customer emails and reply guidelines are processed without a database.
- Sample emails and reply guidelines are hardcoded.
- No embeddings, vector database or retrieval-augmented generation are used.
- Human review is flagged but not performed automatically.
- Actual customer email integrations are not included.

## Security Considerations

- Store API credentials in environment variables.
- Never commit `.env` or real customer information.
- Use synthetic email data during development.
- Review generated drafts before using them with real customers.
- Configure an appropriate data-handling and privacy policy before production deployment.

## Future Enhancements

- Email platform integration.
- Persistent storage for processed emails.
- Dashboard for monitoring email analysis.
- Advanced human-review workflows.
- Authentication and authorization for API access.
- Production logging and monitoring.

## License

This project is developed for educational and demonstration purposes.
