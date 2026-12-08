# checks: condition-evals-to-constant
"""Conditions that always give the same result."""


def clean(sentence):
    """Astroid works out a comparison between constants."""
    if " " == 0 and " " == 1:  # [condition-evals-to-constant]
        return ""
    if sentence == 0 and " " == 1:  # [condition-evals-to-constant]
        return ""
    return sentence
