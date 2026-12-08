# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# Derived from Pylint's pylint/checkers/base/basic_checker.py. See NOTICE.

"""Calls to the builtin eval() and exec()."""
import ast

from ..astutils import FUNCTIONS, enclosing
from ..registry import on
from .name_bindings import bindings

SYMBOLS = {"eval": "eval-used", "exec": "exec-used"}
FRAMES = (ast.Module, ast.ClassDef, ast.Lambda, *FUNCTIONS)


@on(ast.Call)
def eval_used(node, module):
    function = node.func
    if not isinstance(function, ast.Name) or function.id not in SYMBOLS:
        return
    frame = enclosing(node, *FRAMES)
    if function.id in bindings(frame, module) or function.id in bindings(module.tree, module):
        return
    yield SYMBOLS[function.id], node, None
