# checks: unknown-option-value, disallowed-name, unused-variable
"""Disable comments."""


def own_line(value):
    """A comment on its own line applies to the rest of the block."""
    if value:
        # pylint: disable=unused-variable
        first = 1
    second = 2  # [unused-variable]


def same_line():
    """A comment after code applies to that line."""
    first = 1  # pylint: disable=unused-variable, nonsense-name  # [unknown-option-value]
    second = 2  # [unused-variable]
    # pylint: disable-next=W0612
    third = 3
    fourth = 4  # pylint: disable=C  # [unused-variable]
