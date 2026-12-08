# checks: unused-variable
"""Where a disable comment applies."""
import functools


def after_code():
    """A comment after code applies to that line."""
    first = 1  # pylint: disable=unused-variable
    second = 2  # [unused-variable]


def on_def_line():  # pylint: disable=unused-variable
    """A comment on the def line applies to the def line."""
    first = 1  # [unused-variable]


def on_docstring_line():
    """A comment on the docstring line applies to the function."""  # pylint: disable=unused-variable
    first = 1


def own_line_in_block(value):
    """A comment on its own line applies to the rest of its block."""
    if value:
        # pylint: disable=unused-variable
        first = 1
    else:
        second = 2  # [unused-variable]
    third = 3  # [unused-variable]


def on_else_line(value):
    """A comment on the else line applies to the else block."""
    if value:
        first = 1  # [unused-variable]
    else:  # pylint: disable=unused-variable
        second = 2
    third = 3  # [unused-variable]


def on_try_lines():
    """Comments on the lines that open the blocks of a try statement."""
    try:  # pylint: disable=unused-variable
        first = 1
    except ValueError:  # pylint: disable=unused-variable
        second = 2  # [unused-variable]
    except:  # pylint: disable=unused-variable,bare-except
        third = 3
    finally:  # pylint: disable=unused-variable
        fourth = 4
        fifth = 5  # [unused-variable]


@functools.cache  # pylint: disable=unused-variable
def on_decorator_line():
    """A comment on a decorator line applies to that line."""
    first = 1  # [unused-variable]


def enabled_again(value):
    """An enable comment ends at the end of its block."""
    # pylint: disable=unused-variable
    first = 1
    if value:
        # pylint: enable=unused-variable
        second = 2  # [unused-variable]
    third = 3
    # pylint: enable=unused-variable
    fourth = 4  # [unused-variable]
    # pylint: disable-next=unused-variable
    fifth = 5
    sixth = [  # [unused-variable]
        1,
    ]  # pylint: disable=unused-variable
    seventh = 7  # pylint: disable=W0612
    eighth = 8  # pylint: disable=W
    ninth = 9  # pylint: disable=C  # [unused-variable]


class OnClassLine:  # pylint: disable=unused-variable
    """A comment on the class line applies to the class."""

    def method(self):
        """Return nothing."""
        first = 1
