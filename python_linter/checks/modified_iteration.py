# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# Derived from Pylint's pylint/checkers/modified_iterating_checker.py. See NOTICE.

"""Lists and dicts that are changed inside a `for` loop over them."""
import ast

from ..classes.attributes import attribute_values
from ..names import name_values
from ..registry import on

LIST_MODIFIERS = frozenset({"append", "remove"})
LITERALS = (ast.List, ast.Dict, ast.Set)
LITERAL_NAMES = {ast.List: "list", ast.Dict: "dict", ast.Set: "set"}
SYMBOLS = {ast.List: "modified-iterating-list", ast.Dict: "modified-iterating-dict"}


@on(ast.For)
def modified_iterating(node, module):
    iterated = literal_value(node.iter, module)
    if type(iterated) not in SYMBOLS:
        return
    name = display_name(node.iter)
    for statement in node.body:
        for child in ast.walk(statement):
            if modifies(child, node, iterated, module):
                yield SYMBOLS[type(iterated)], child, (name,)


def display_name(node):
    """The name Pylint shows for the iterated object: the variable, the attribute, or the literal's type."""
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return LITERAL_NAMES[type(node)]


def modifies(node, loop, iterated, module):
    """True if the node deletes the loop variable, or changes the list or dict that the loop goes over."""
    if isinstance(node, ast.Delete):
        return deletes_loop_variable(node, loop)
    if not isinstance(loop.iter, ast.Name):
        return False
    if isinstance(iterated, ast.List):
        return changes_list(node, loop.iter, iterated, module)
    return changes_dict(node, loop, iterated, module)


def deletes_loop_variable(node, loop):
    if not isinstance(loop.target, (ast.Name, ast.Tuple, ast.List)):
        return False
    names = {target.id for target in ast.walk(loop.target) if isinstance(target, ast.Name)}
    return any(isinstance(target, ast.Name) and target.id in names for target in node.targets)


def changes_list(node, iterated_name, iterated, module):
    if not (isinstance(node, ast.Expr) and isinstance(node.value, ast.Call)):
        return False
    func = node.value.func
    return (isinstance(func, ast.Attribute) and isinstance(func.value, ast.Name) and func.attr in LIST_MODIFIERS
            and func.value.id == iterated_name.id and literal_value(func.value, module) is iterated)


def changes_dict(node, loop, iterated, module):
    """True for `name[key] = value` on the iterated dict, unless the key is the loop variable."""
    if not (isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Subscript)):
        return False
    target = node.targets[0]
    if not isinstance(target.value, ast.Name) or target.value.id != loop.iter.id:
        return False
    if isinstance(loop.target, ast.Name) and isinstance(target.slice, ast.Name) and target.slice.id == loop.target.id:
        return False
    return literal_value(target.value, module) is iterated


def literal_value(node, module):
    """The list, dict or set literal that the node is, or that the name or `self` attribute is assigned, or None."""
    if isinstance(node, (ast.Name, ast.Attribute)):
        values = name_values(node, module) if isinstance(node, ast.Name) else attribute_values(node, module)
        node = values[0] if values and len(values) == 1 else None
    return node if isinstance(node, LITERALS) else None
