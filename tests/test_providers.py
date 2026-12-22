import sys
from types import SimpleNamespace

import pytest

from mythopraxis.providers import IncompleteReplyError, call_provider


def test_openai_provider_is_loaded_lazily(monkeypatch) -> None:
    response = SimpleNamespace(output_text="provider response")
    client = SimpleNamespace(responses=SimpleNamespace(create=lambda **kwargs: response))
    monkeypatch.setitem(sys.modules, "openai", SimpleNamespace(OpenAI=lambda: client))

    assert call_provider("openai:test-model", "hello", 7) == "provider response"


def test_unknown_provider_prefix_is_rejected() -> None:
    try:
        call_provider("unknown:model", "hello", 1)
    except ValueError as error:
        assert "unknown provider" in str(error)
    else:
        raise AssertionError("unknown provider must be rejected")


def fake_anthropic(monkeypatch, stop_reason: str) -> None:
    response = SimpleNamespace(stop_reason=stop_reason, content=[SimpleNamespace(type="text", text="half an ans")])
    client = SimpleNamespace(messages=SimpleNamespace(create=lambda **kwargs: response))
    monkeypatch.setitem(sys.modules, "anthropic", SimpleNamespace(Anthropic=lambda: client))


def test_finished_anthropic_reply_is_returned(monkeypatch) -> None:
    fake_anthropic(monkeypatch, "end_turn")
    assert call_provider("anthropic:test-model", "hello", 1) == "half an ans"


@pytest.mark.parametrize("stop_reason", ["max_tokens", "refusal"])
def test_unfinished_anthropic_reply_is_never_scored(monkeypatch, stop_reason) -> None:
    fake_anthropic(monkeypatch, stop_reason)
    with pytest.raises(IncompleteReplyError, match=stop_reason):
        call_provider("anthropic:test-model", "hello", 1)


def test_unfinished_openai_reply_is_never_scored(monkeypatch) -> None:
    response = SimpleNamespace(output_text="half", status="incomplete")
    client = SimpleNamespace(responses=SimpleNamespace(create=lambda **kwargs: response))
    monkeypatch.setitem(sys.modules, "openai", SimpleNamespace(OpenAI=lambda: client))
    with pytest.raises(IncompleteReplyError, match="incomplete"):
        call_provider("openai:test-model", "hello", 1)
