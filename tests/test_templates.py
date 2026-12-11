import pytest

from prompts.templates import support_summary


def test_prompt_contains_untrusted_input_boundary_and_output_contract():
    prompt = support_summary("  synthetic ticket  ")
    assert "<TICKET>\nsynthetic ticket\n</TICKET>" in prompt
    assert "Return JSON" in prompt
    assert "untrusted data" in prompt


def test_rejects_empty_ticket():
    with pytest.raises(ValueError, match="must not be empty"):
        support_summary(" \n ")
