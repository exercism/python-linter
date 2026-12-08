# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# Derived from Pylint's pylint/checkers/classes/special_methods_checker.py and pylint/checkers/utils.py. See NOTICE.

"""Special methods with the wrong number of parameters, and a __str__ that returns something else."""
import ast

from ..astutils import FUNCTIONS, docstring_node, walk_scope
from ..registry import on
from .class_info import BUILTIN_CLASSES, ancestors, local_class
from .class_members import method_type, owner_class

# How many parameters each special method takes after `self`. None means any number.
_PARAMETERS = {
    None: ("__new__", "__init__", "__call__", "__init_subclass__"),
    0: ("__del__", "__repr__", "__str__", "__bytes__", "__hash__", "__bool__", "__dir__", "__len__",
        "__length_hint__", "__iter__", "__reversed__", "__neg__", "__pos__", "__abs__", "__invert__", "__complex__",
        "__int__", "__float__", "__index__", "__trunc__", "__floor__", "__ceil__", "__enter__", "__aenter__",
        "__getnewargs_ex__", "__getnewargs__", "__getstate__", "__reduce__", "__copy__", "__unicode__",
        "__nonzero__", "__await__", "__aiter__", "__anext__", "__fspath__", "__subclasses__"),
    1: ("__format__", "__lt__", "__le__", "__eq__", "__ne__", "__gt__", "__ge__", "__getattr__", "__getattribute__",
        "__delattr__", "__delete__", "__instancecheck__", "__subclasscheck__", "__getitem__", "__missing__",
        "__delitem__", "__contains__", "__add__", "__sub__", "__mul__", "__truediv__", "__floordiv__",
        "__rfloordiv__", "__mod__", "__divmod__", "__lshift__", "__rshift__", "__and__", "__xor__", "__or__",
        "__radd__", "__rsub__", "__rmul__", "__rtruediv__", "__rmod__", "__rdivmod__", "__rpow__", "__rlshift__",
        "__rrshift__", "__rand__", "__rxor__", "__ror__", "__iadd__", "__isub__", "__imul__", "__itruediv__",
        "__ifloordiv__", "__imod__", "__ilshift__", "__irshift__", "__iand__", "__ixor__", "__ior__", "__ipow__",
        "__setstate__", "__reduce_ex__", "__deepcopy__", "__cmp__", "__matmul__", "__rmatmul__", "__imatmul__",
        "__div__"),
    2: ("__setattr__", "__get__", "__set__", "__setitem__", "__set_name__"),
    3: ("__exit__", "__aexit__"),
    (0, 1): ("__round__",),
    (1, 2): ("__pow__",),
}
SPECIAL_METHODS = {name: count for count, names in _PARAMETERS.items() for name in names}
NON_STR_LITERALS = (ast.List, ast.Tuple, ast.Dict, ast.Set, ast.Lambda, ast.ListComp, ast.SetComp, ast.DictComp)


@on(*FUNCTIONS)
def unexpected_special_method_signature(node, module):
    expected = SPECIAL_METHODS.get(node.name)
    arguments = node.args
    if expected is None or owner_class(node) is None or not (arguments.args or arguments.vararg):
        return
    parameters = arguments.args if method_type(node, module) == "staticmethod" else arguments.args[1:]
    optional = len(arguments.defaults)
    mandatory = len(parameters) - optional
    if isinstance(expected, tuple):
        wrong = mandatory not in expected
        expected = f"between {expected[0]} or {expected[1]}"
    else:
        missing = expected - mandatory
        wrong = missing < 0 or (missing > 0 and optional < missing and not arguments.vararg)
    if wrong:
        given = mandatory + optional
        yield "unexpected-special-method-signature", node, (node.name, expected, given, "was" if given <= 1 else "were")


@on(*FUNCTIONS)
def invalid_str_returned(node, module):
    if node.name == "__str__" and owner_class(node) is not None and _returns_non_str(node, module):
        yield "invalid-str-returned", node, None


def _returns_non_str(function, module):
    """True if the function's one result is something Pylint can tell isn't a string."""
    returns = []
    for child in walk_scope(function):
        if isinstance(child, (ast.Yield, ast.YieldFrom)):
            return True
        if isinstance(child, ast.Return):
            returns.append(child)
    if not returns:
        return _returns_none(function)
    if len(returns) > 1:
        return False
    value = returns[0].value
    if value is None or isinstance(value, NON_STR_LITERALS):
        return True
    if isinstance(value, ast.Constant):
        return not isinstance(value.value, str)
    if isinstance(value, ast.Call) and isinstance(value.func, ast.Name):
        return _creates_non_str(value.func, returns[0], module)
    return False


def _returns_none(function):
    """True if a function without return statements gives None. A body of `pass`, `...` or `raise` gives no value."""
    body = function.body[1:] if docstring_node(function) else function.body
    if not body:
        return False
    first = body[0]
    if isinstance(first, (ast.Raise, ast.Pass)):
        return False
    is_ellipsis = isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and first.value.value is ...
    return not (is_ellipsis and len(body) == 1)


def _creates_non_str(name, context, module):
    """True if calling the name creates an instance of a class that isn't a string."""
    klass = local_class(name.id, context, module)
    if klass:
        bases = ancestors(klass, module)
        return all(isinstance(base, ast.ClassDef) or base == "builtins.object" for base in bases)
    if klass is None and name.id in BUILTIN_CLASSES and name.id not in module.bound_names:
        return not issubclass(BUILTIN_CLASSES[name.id], str)
    return False
