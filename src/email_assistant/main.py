import argparse

import uvicorn

from email_assistant.cli.app import run_cli


def main() -> None:
    parser = argparse.ArgumentParser(
        description="AI Customer Email Assistant",
    )

    parser.add_argument(
        "--mode",
        choices=["cli", "api"],
        default="cli",
        help="Application execution mode.",
    )

    parser.add_argument(
        "--host",
        default="127.0.0.1",
        help="Host address for the API server.",
    )

    parser.add_argument(
        "--port",
        type=int,
        default=8000,
        help="Port number for the API server.",
    )

    parser.add_argument(
        "--reload",
        action="store_true",
        help="Enable automatic API server reload.",
    )

    args = parser.parse_args()

    if args.mode == "cli":
        run_cli()
        return

    uvicorn.run(
        "email_assistant.api.app:app",
        host=args.host,
        port=args.port,
        reload=args.reload,
    )


if __name__ == "__main__":
    main()
