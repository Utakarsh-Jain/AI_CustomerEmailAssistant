from fastapi import FastAPI

from email_assistant.api.routes import router


def create_app() -> FastAPI:
    app = FastAPI(
        title="AI Customer Email Assistant",
        description=(
            "An AI-powered application that analyses customer "
            "emails and generates professional reply drafts."
        ),
        version="0.1.0",
    )

    app.include_router(router)

    return app


app = create_app()
