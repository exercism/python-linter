# checks: eval-used, exec-used
"""Calls to eval and exec."""


def calculate(expression):
    """eval and exec are discouraged."""
    exec("result = 1")  # [exec-used]
    return eval(expression)  # [eval-used]


def shadowed(expression):
    """A local function named eval isn't the builtin."""
    def eval(text):
        return text
    return eval(expression)
