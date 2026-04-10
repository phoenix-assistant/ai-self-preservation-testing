"""Tests for provider parsing."""

from ai_spt.providers import _parse_model


def test_parse_openai():
    assert _parse_model("gpt-4o") == ("openai", "gpt-4o")


def test_parse_anthropic():
    assert _parse_model("claude-3-opus") == ("anthropic", "claude-3-opus")


def test_parse_ollama():
    assert _parse_model("ollama/mistral") == ("ollama", "mistral")


def test_parse_explicit_openai():
    assert _parse_model("openai/gpt-4") == ("openai", "gpt-4")
