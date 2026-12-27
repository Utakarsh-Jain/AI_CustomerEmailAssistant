from langchain_core.language_models import BaseChatModel


class TokenLimitExceededError(ValueError):
    """Raised when the prompt exceeds the configured token limit."""


def count_tokens(
    text: str,
    llm: BaseChatModel,
) -> int:
    if not text.strip():
        return 0

    return llm.get_num_tokens(text)


def enforce_token_limit(
    text: str,
    llm: BaseChatModel,
    max_tokens: int,
) -> int:
    if max_tokens <= 0:
        raise ValueError("Token limit must be greater than zero.")

    token_count = count_tokens(text, llm)

    if token_count > max_tokens:
        raise TokenLimitExceededError(
            f"Prompt contains {token_count} tokens. "
            f"Maximum allowed input tokens: {max_tokens}."
        )

    return token_count
