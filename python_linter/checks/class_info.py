# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# Derived from Pylint's pylint/checkers/classes/class_checker.py and astroid's ClassDef. See NOTICE.

"""What a class's bases are, read from the syntax of one file."""
import ast
import builtins
import importlib
import sys
from collections import defaultdict
from functools import cache
from weakref import WeakKeyDictionary

from ..astutils import block_of, dotted_name, scope_of

# Standard library modules that are cheap and safe to import, to read the classes that solutions subclass.
SAFE_MODULES = frozenset({
    "abc", "argparse", "collections", "collections.abc", "dataclasses", "datetime", "decimal", "enum", "fractions",
    "functools", "html.parser", "io", "itertools", "json", "numbers", "random", "string", "threading", "typing",
    "unittest",
})
ENUM_BASES = frozenset({"enum.Enum", "enum.IntEnum", "enum.StrEnum", "enum.Flag", "enum.IntFlag", "enum.ReprEnum"})
TYPED_BASES = frozenset({"typing.NamedTuple", "typing.TypedDict"})
# Standard library classes that give their subclasses no public methods.
EMPTY_BASES = frozenset(
    f"{module}.{name}"
    for module in ("typing", "collections.abc")
    for name in ("Hashable", "Awaitable", "AsyncIterable", "AsyncIterator", "Iterable", "Iterator", "Reversible",
                 "Sized", "Container", "Collection", "Callable")
) | {"abc.ABC", "typing.Protocol", "typing.Generic"}
# A base this file can't name, such as `namedtuple("Point", "x y")`, which Pylint can infer.
UNKNOWN = "?"

_INDEXES = WeakKeyDictionary()


def resolve(expression, module, context):
    """What a base class expression refers to.

    Returns a ClassDef from this file, the qualified name of a builtin or standard library class
    ('builtins.dict', 'enum.Enum'), or None if Pylint can't resolve it either (an undefined name,
    a class defined later, or a module that isn't in the standard library).
    `context` is the statement that uses the expression.
    """
    if isinstance(expression, ast.Subscript):
        expression = expression.value
    if isinstance(expression, ast.Name):
        found = local_class(expression.id, context, module)
        if found is not None:
            return UNKNOWN if found and _has_alternatives(found, module) else found or None
        index = _index(module)
        if expression.id in index.imports:
            return _standard(index.imports[expression.id])
        if expression.id in BUILTIN_CLASSES and expression.id not in module.bound_names:
            return f"builtins.{expression.id}"
        return None
    if isinstance(expression, ast.Call):
        return UNKNOWN
    name = dotted_name(expression)
    if name is None:
        return None
    head, _, rest = name.partition(".")
    imported = _index(module).imports.get(head)
    return _standard(f"{imported}.{rest}") if imported else None


def local_class(name, context, module):
    """The class called `name` that is visible from `context`.

    Returns the ClassDef, False if the name is a class of this file defined after `context` in the
    same scope, or None if no class of that name is visible.
    """
    index = _index(module)
    candidates = index.classes.get(name)
    if not candidates:
        return None
    first = True
    scope = scope_of(context)
    while scope is not None:
        if first or not isinstance(scope, ast.ClassDef):
            here = [candidate for candidate in candidates if index.class_scopes[candidate] is scope]
            if here:
                if not first:
                    return here[-1]
                before = [candidate for candidate in here if candidate.lineno < context.lineno]
                return before[-1] if before else False
        first = False
        scope = scope_of(scope)
    return None


def _has_alternatives(klass, module):
    """True if another class of the same name in the same scope is defined in another block, such as an `else`."""
    index = _index(module)
    block = block_of(klass)
    return any(block_of(other) is not block and index.class_scopes[other] is index.class_scopes[klass]
               for other in index.classes[klass.name])


def ancestors(klass, module):
    """Every base class, depth first, each once. Bases that can't be resolved are left out."""
    seen = {klass}
    stack = [klass]
    found = []
    while stack:
        current = stack.pop()
        new = []
        for base in direct_bases(current, module):
            if base in seen:
                continue
            seen.add(base)
            found.append(base)
            if isinstance(base, ast.ClassDef):
                new.append(base)
        stack.extend(reversed(new))
    return found


def method_resolution_order(klass, module):
    """The class's bases in Python's method resolution order, or in `ancestors` order if they have none."""
    try:
        return _linearize(klass, module, set())[1:]
    except ValueError:
        return ancestors(klass, module)


def _linearize(klass, module, visiting):
    if not isinstance(klass, ast.ClassDef):
        return [klass] if klass == "builtins.object" else [klass, "builtins.object"]
    if klass in visiting:
        raise ValueError("circular bases")
    visiting = visiting | {klass}
    bases = direct_bases(klass, module)
    sequences = [_linearize(base, module, visiting) for base in bases] + [list(bases)]
    order = [klass]
    while any(sequences):
        sequences = [sequence for sequence in sequences if sequence]
        head = next((sequence[0] for sequence in sequences
                     if not any(sequence[0] in other[1:] for other in sequences)), None)
        if head is None:
            raise ValueError("inconsistent method resolution order")
        order.append(head)
        sequences = [sequence[1:] if sequence[0] == head else sequence for sequence in sequences]
    return order


def direct_bases(klass, module):
    """The resolved bases of a class. A class with no bases has 'builtins.object'."""
    if not klass.bases:
        return ["builtins.object"]
    return [base for base in (resolve(base, module, klass) for base in klass.bases) if base is not None]


def class_type(klass, module, seen=None):
    """'class', 'exception' or 'metaclass' as astroid decides it, or None if a base outside the file decides it."""
    if is_metaclass(klass, module):
        return "metaclass"
    if klass.name.endswith("Exception"):
        return "exception"
    seen = seen or {klass}
    for base in direct_bases(klass, module):
        if isinstance(base, ast.ClassDef):
            if base in seen:
                continue
            seen.add(base)
            kind = class_type(base, module, seen)
            if kind is None or kind == "exception":
                return kind
        elif runtime_class(base) is not None:
            if issubclass(runtime_class(base), BaseException):
                return "exception"
        elif base not in ENUM_BASES | TYPED_BASES | EMPTY_BASES:
            return None
    return "class"


def is_metaclass(klass, module, seen=None):
    if klass.name == "type":
        return True
    seen = seen or {klass}
    for base in direct_bases(klass, module):
        if isinstance(base, ast.ClassDef):
            if base not in seen:
                seen.add(base)
                if is_metaclass(base, module, seen):
                    return True
        elif runtime_class(base) is not None and issubclass(runtime_class(base), type):
            return True
    return False


@cache
def runtime_class(name):
    """The class for a qualified name such as 'builtins.dict' or 'unittest.TestCase', or None.

    Only builtins and the modules in SAFE_MODULES are looked up, since importing a module can have side effects.
    """
    module_name, _, attribute = name.rpartition(".")
    if module_name == "builtins":
        found = BUILTIN_CLASSES.get(attribute)
    elif module_name in SAFE_MODULES:
        found = getattr(importlib.import_module(module_name), attribute, None)
    else:
        found = None
    return found if isinstance(found, type) else None


def _standard(name):
    """The name if it belongs to the standard library, which Pylint can import, else None."""
    return name if name.split(".")[0] in STANDARD_MODULES else None


class _Index:
    """Facts about one file that several class checks share."""

    def __init__(self, module):
        self.classes = defaultdict(list)
        self.class_scopes = {}
        for node in sorted(module.of_type(ast.ClassDef), key=lambda node: node.lineno):
            self.class_scopes[node] = scope_of(node)
            self.classes[node.name].append(node)
        self.imports = {}
        for node in sorted(module.of_type(ast.Import, ast.ImportFrom), key=lambda node: node.lineno):
            for alias in node.names:
                if isinstance(node, ast.Import):
                    bound = alias.asname or alias.name.split(".")[0]
                    self.imports[bound] = alias.name if alias.asname else bound
                elif not node.level and alias.name != "*":
                    self.imports[alias.asname or alias.name] = f"{node.module}.{alias.name}"


def imports(module):
    """{bound name: qualified name} for the file's absolute imports, such as {'Enum': 'enum.Enum'}."""
    return _index(module).imports


def _index(module):
    index = _INDEXES.get(module)
    if index is None:
        index = _INDEXES[module] = _Index(module)
    return index


BUILTIN_CLASSES = {name: value for name, value in vars(builtins).items() if isinstance(value, type)}
STANDARD_MODULES = frozenset(sys.stdlib_module_names) | {"builtins"}
