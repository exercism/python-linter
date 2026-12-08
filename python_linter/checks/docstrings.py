# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# Derived from Pylint's pylint/checkers/base/docstring_checker.py. See NOTICE.

"""Missing and empty docstrings."""
import ast

from ..astutils import FUNCTIONS, docstring_node
from ..registry import on


@on(ast.Module)
def missing_module_docstring(node, module):
    if not node.body:
        return
    docstring = docstring_node(node)
    if docstring is None:
        yield "missing-module-docstring", 1, None
    elif not docstring.value.strip():
        yield "empty-docstring", 1, ("module",)
