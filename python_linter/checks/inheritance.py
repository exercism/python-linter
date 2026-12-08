# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# Derived from Pylint's pylint/checkers/classes/class_checker.py. See NOTICE.

"""Bases that every class has anyway."""
import ast

from ..registry import on
from .class_info import resolve


@on(ast.ClassDef)
def useless_object_inheritance(node, module):
    for base in node.bases:
        found = resolve(base, module, node)
        if found == "builtins.object" or (isinstance(found, ast.ClassDef) and found.name == "object"):
            yield "useless-object-inheritance", node, (node.name,)
