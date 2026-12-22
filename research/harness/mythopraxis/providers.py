"""Lazy provider adapters for explicitly authorized live evaluations."""

# Current models think before they answer, and thinking counts towards this limit.
MAX_OUTPUT_TOKENS = 8192


class IncompleteReplyError(RuntimeError):
    """The provider stopped before finishing its reply, so the text must not be scored."""


def call_provider(model: str, prompt: str, seed: int) -> str:
    """Call the provider named by a `provider:model-id` string."""
    del seed
    try:
        provider, model_id = model.split(":", 1)
    except ValueError as error:
        raise ValueError("model must use provider:model-id syntax") from error
    if provider == "openai":
        try:
            from openai import OpenAI
        except ImportError as error:
            raise RuntimeError("install mythopraxis[providers] to run OpenAI evaluations") from error
        response = OpenAI().responses.create(model=model_id, input=prompt, max_output_tokens=MAX_OUTPUT_TOKENS)
        if getattr(response, "status", "completed") != "completed":
            raise IncompleteReplyError(f"{model} stopped early: {response.status}")
        return response.output_text
    if provider == "anthropic":
        try:
            from anthropic import Anthropic
        except ImportError as error:
            raise RuntimeError("install mythopraxis[providers] to run Anthropic evaluations") from error
        response = Anthropic().messages.create(
            model=model_id,
            max_tokens=MAX_OUTPUT_TOKENS,
            messages=[{"role": "user", "content": prompt}],
        )
        if response.stop_reason != "end_turn":
            raise IncompleteReplyError(f"{model} stopped early: {response.stop_reason}")
        return "".join(block.text for block in response.content if getattr(block, "type", "") == "text")
    raise ValueError(f"unknown provider: {provider}")
