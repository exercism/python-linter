# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# Derived from Pylint's pylint/checkers/utils.py and astroid's nodes/scoped_nodes/scoped_nodes.py
# (LGPL-2.1-or-later, https://github.com/pylint-dev/astroid). See NOTICE.

"""What astroid works out about the file's functions and classes: methods, abstract methods and ancestors."""
import ast

from ...scopes import body
from .inference import binding_of, qualified_name

ABSTRACT_DECORATORS = frozenset({"abc.abstractmethod", "abc.abstractproperty"})
DESCRIPTORS = ("staticmethod", "classmethod")


def is_method(scopes, function):
    return isinstance(scopes.frame(scopes.parent(function)), ast.ClassDef)


def function_type(scopes, function):
    """'staticmethod' or 'classmethod' for a function decorated with one, else 'method' or 'function'."""
    for decorator in function.decorator_list:
        if isinstance(decorator, ast.Name) and decorator.id in DESCRIPTORS:
            return decorator.id
    return "method" if is_method(scopes, function) else "function"


def is_abstract(scopes, function):
    """astroid's is_abstract: an abstractmethod, or a body that starts with `pass` or raises NotImplementedError."""
    for decorator in function.decorator_list:
        if qualified_name(scopes, decorator) in ABSTRACT_DECORATORS:
            return True
    statements = body(function)
    if not statements:
        return True
    first = statements[0]
    if isinstance(first, ast.Raise) and first.exc is not None and any(
            isinstance(n, ast.Name) and n.id == "NotImplementedError" for n in ast.walk(first.exc)):
        return True
    return isinstance(first, ast.Pass)


def class_ancestors(scopes, klass, seen=None):
    """The classes of the file that `klass` inherits from, in astroid's order."""
    seen = set() if seen is None else seen
    for base in klass.bases:
        parent = binding_of(scopes, base) if isinstance(base, ast.Name) else None
        if isinstance(parent, ast.ClassDef) and parent not in seen:
            seen.add(parent)
            yield parent
            yield from class_ancestors(scopes, parent, seen)
