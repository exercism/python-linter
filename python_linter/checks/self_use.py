# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# Derived from Pylint's pylint/extensions/no_self_use.py and pylint/checkers/utils.py. See NOTICE.

"""Methods that never use their instance."""
import ast
import builtins
import inspect

from ..astutils import BUILTIN_NAMES, FUNCTIONS, docstring_node, frame_of, name_values, walk_scope
from ..registry import on

SPECIAL_METHODS = frozenset({
    "__new__", "__init__", "__call__", "__init_subclass__", "__del__", "__repr__", "__str__", "__bytes__",
    "__hash__", "__bool__", "__dir__", "__len__", "__length_hint__", "__iter__", "__reversed__", "__neg__",
    "__pos__", "__abs__", "__invert__", "__complex__", "__int__", "__float__", "__index__", "__trunc__",
    "__floor__", "__ceil__", "__enter__", "__aenter__", "__getnewargs_ex__", "__getnewargs__", "__getstate__",
    "__reduce__", "__copy__", "__unicode__", "__nonzero__", "__await__", "__aiter__", "__anext__", "__fspath__",
    "__subclasses__", "__format__", "__lt__", "__le__", "__eq__", "__ne__", "__gt__", "__ge__", "__getattr__",
    "__getattribute__", "__delattr__", "__delete__", "__instancecheck__", "__subclasscheck__", "__getitem__",
    "__missing__", "__delitem__", "__contains__", "__add__", "__sub__", "__mul__", "__truediv__", "__floordiv__",
    "__rfloordiv__", "__mod__", "__divmod__", "__lshift__", "__rshift__", "__and__", "__xor__", "__or__",
    "__radd__", "__rsub__", "__rmul__", "__rtruediv__", "__rmod__", "__rdivmod__", "__rpow__", "__rlshift__",
    "__rrshift__", "__rand__", "__rxor__", "__ror__", "__iadd__", "__isub__", "__imul__", "__itruediv__",
    "__ifloordiv__", "__imod__", "__ilshift__", "__irshift__", "__iand__", "__ixor__", "__ior__", "__ipow__",
    "__setstate__", "__reduce_ex__", "__deepcopy__", "__cmp__", "__matmul__", "__rmatmul__", "__imatmul__",
    "__div__", "__setattr__", "__get__", "__set__", "__setitem__", "__set_name__", "__exit__", "__aexit__",
    "__round__", "__pow__",
})
DESCRIPTORS = frozenset({"classmethod", "staticmethod"})
IMPLICIT_CLASSMETHODS = frozenset({"__new__", "__init_subclass__", "__class_getitem__"})
ABSTRACT_DECORATORS = frozenset({"abc.abstractmethod", "abc.abstractproperty"})
PROPERTY_CLASSES = frozenset({"builtins.property", "functools.cached_property", "abc.abstractproperty"})
OVERLOAD_DECORATORS = frozenset({"typing.overload", "typing_extensions.overload"})
PROTOCOLS = frozenset({"typing.Protocol", "typing_extensions.Protocol"})


@on(*FUNCTIONS)
def no_self_use(node, module):
    cls = frame_of(node)
    if not isinstance(cls, ast.ClassDef) or node.name in SPECIAL_METHODS or method_type(node, cls) != "method":
        return
    arguments = node.args.posonlyargs or node.args.args
    if not arguments or uses_name(node, arguments[0].arg):
        return
    decorators = [qualified_name(decorator, module) for decorator in node.decorator_list]
    if (is_abstract(node, decorators) or any(is_property_class(name, module) for name in decorators)
            or any(name in OVERLOAD_DECORATORS for name in decorators)
            or has_bare_super_call(node) or is_protocol(cls, module) or overrides_a_method(cls, node.name, module)):
        return
    yield "no-self-use", node, None


def method_type(function, cls):
    """'staticmethod', 'classmethod' or 'method', as astroid decides it from the decorators and the name."""
    for statement in cls.body:
        if (isinstance(statement, ast.Assign) and isinstance(statement.value, ast.Call)
                and isinstance(statement.value.func, ast.Name) and statement.value.func.id in DESCRIPTORS
                and any(isinstance(target, ast.Name) and target.id == function.name for target in statement.targets)
                and any(isinstance(arg, ast.Name) and arg.id == function.name for arg in statement.value.args)):
            return statement.value.func.id
    if function.name in IMPLICIT_CLASSMETHODS:
        return "classmethod"
    for decorator in function.decorator_list:
        if isinstance(decorator, ast.Name) and decorator.id in DESCRIPTORS:
            return decorator.id
        if (isinstance(decorator, ast.Attribute) and decorator.attr in DESCRIPTORS
                and isinstance(decorator.value, ast.Name) and decorator.value.id == "builtins"):
            return decorator.attr
    return "method"


def uses_name(function, name):
    """True if the function reads the name, outside the methods of any class nested in it."""
    stack = list(ast.iter_child_nodes(function))
    while stack:
        node = stack.pop()
        if isinstance(node, ast.Name):
            if node.id == name and isinstance(node.ctx, ast.Load):
                return True
        elif isinstance(node, FUNCTIONS) and isinstance(frame_of(node), ast.ClassDef):
            continue
        stack.extend(ast.iter_child_nodes(node))
    return False


def is_abstract(function, decorators):
    """True for an abstract method, or one whose body is empty, `pass` or raises NotImplementedError."""
    if any(name in ABSTRACT_DECORATORS for name in decorators):
        return True
    body = function.body[1:] if docstring_node(function) else function.body
    if not body:
        return True
    first = body[0]
    if isinstance(first, ast.Raise):
        return first.exc is not None and any(
            isinstance(name, ast.Name) and name.id == "NotImplementedError" for name in ast.walk(first.exc))
    return isinstance(first, ast.Pass)


def is_property_class(name, module):
    """True for property, functools.cached_property, or a class in the file that subclasses one of them."""
    if isinstance(name, ast.ClassDef):
        return any(is_property_class(qualified_name(base, module), module) for base in name.bases)
    return name in PROPERTY_CLASSES


def has_bare_super_call(function):
    return any(isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "super"
               and not node.args for node in ast.walk(function))


def is_protocol(cls, module):
    return any(qualified_name(base.value if isinstance(base, ast.Subscript) else base, module) in PROTOCOLS
               for base in cls.bases)


def qualified_name(node, module):
    """'functools.cached_property' for a name or attribute that an import gives, 'builtins.property' for a builtin,
    or the class or function defined in the file. None otherwise."""
    if isinstance(node, ast.Attribute):
        base = qualified_name(node.value, module)
        return f"{base}.{node.attr}" if isinstance(base, str) and not base.startswith("builtins.") else None
    if not isinstance(node, ast.Name):
        return None
    if node.id not in module.bound_names:
        return f"builtins.{node.id}" if node.id in BUILTIN_NAMES else None
    values = name_values(node, module)
    if not values or len(values) != 1:
        return None
    value = values[0]
    if isinstance(value, (ast.ClassDef, *FUNCTIONS)):
        return value
    if isinstance(value, ast.ImportFrom) and not value.level:
        return next((f"{value.module}.{alias.name}" for alias in value.names
                     if (alias.asname or alias.name) == node.id), None)
    if isinstance(value, ast.Import):
        return next((alias.name if alias.asname else node.id for alias in value.names
                     if (alias.asname or alias.name).split(".")[0] == node.id), None)
    return None


def overrides_a_method(cls, name, module, seen=None):
    """True if a base class other than object defines a method with this name."""
    seen = seen if seen is not None else {cls}
    for base in cls.bases:
        base = qualified_name(base.value if isinstance(base, ast.Subscript) else base, module)
        if isinstance(base, ast.ClassDef) and base not in seen:
            seen.add(base)
            if defines_method(base, name) or overrides_a_method(base, name, module, seen):
                return True
        elif isinstance(base, str) and base.startswith("builtins.") and builtin_defines_method(base[9:], name):
            return True
    return False


def defines_method(cls, name):
    return any(isinstance(node, FUNCTIONS) and node.name == name for node in walk_scope(cls))


def builtin_defines_method(class_name, name):
    cls = getattr(builtins, class_name, None)
    if not isinstance(cls, type):
        return False
    return any(inspect.isroutine(ancestor.__dict__.get(name)) for ancestor in cls.__mro__ if ancestor is not object)
