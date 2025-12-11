# utils/token_utils.py
import tiktoken

model_params = {
    "gpt-4": {"messageOverhead": 3, "contextLimit": 8192},
    "gpt-3.5-turbo": {"messageOverhead": 3, "contextLimit": 4096},
    # Add your own custom model config if needed
}

tokenizer_model_map = {
    "o1": "gpt-4",
    "o3-mini": "gpt-3.5-turbo",
    "gpt-4.1": "gpt-4",
    "gpt-4.1-mini": "gpt-4",
    "gpt-4.1-nano": "gpt-4",
    "gpt-4o-mini": "gpt-3.5-turbo",
}


async def calculate_response_tokens(text: str | None, model: str) -> dict:
    tokenizer_model = tokenizer_model_map.get(model, model)
    params = model_params.get(tokenizer_model)

    if not params:
        raise ValueError(f"Unsupported model for token calculation: {model}")

    try:
        enc = tiktoken.encoding_for_model(tokenizer_model)
    except Exception as e:
        raise ValueError(f"Tokenizer not available for model: {tokenizer_model}") from e

    content_tokens = len(enc.encode(text or ""))
    total_tokens = content_tokens + params["messageOverhead"]

    within_limit = total_tokens <= params["contextLimit"]

    # Warning threshold - for example 90% of context limit
    warning_threshold = 0.9 * params["contextLimit"]
    near_limit_warning = total_tokens >= warning_threshold

    return {
        "tokens": total_tokens,
        "withinLimit": within_limit,
        "nearLimitWarning": near_limit_warning,
        "contextLimit": params["contextLimit"],
        "tokenUsagePercent": round((total_tokens / params["contextLimit"]) * 100, 2),
    }

