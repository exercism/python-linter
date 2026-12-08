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


def reasons():
    """Pylint reads every word after the names as a name, and stops at a semicolon or a second hash."""
    first = 1  # pylint: disable=unused-variable . because of it  # [unknown-option-value, unknown-option-value, unknown-option-value]
    second = 2  ## pylint: disable=unused-variable variable  # [unknown-option-value]
    third = 3  # pylint: disable=unused-variable; a reason
    fourth = 4  # pylint: disable=unused-variable, a b
    fifth = 5  # pylint: disable unused-variable  # [unused-variable]
    sixth = 6  # pylint: disable=unused-variable enable
