# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# Derived from Pylint's pylint/checkers/variables.py and pylint/checkers/utils.py. See NOTICE.

"""Unpacking a sequence into the wrong number of names."""
import ast

from ..astutils import FUNCTIONS, dotted_name, is_builtin_call, is_method, scope_of, source, walk_scope
from ..registry import on

SEQUENCES = (ast.Tuple, ast.List, ast.Set)
ABSTRACT_BASES = frozenset({"ABC", "abc.ABC", "Protocol", "typing.Protocol", "typing_extensions.Protocol"})
ABSTRACT_METACLASSES = frozenset({"ABCMeta", "abc.ABCMeta"})
NAMED_TUPLE_BASES = frozenset({"NamedTuple", "typing.NamedTuple"})
GENERATOR_EXPRESSIONS = (ast.Yield, ast.YieldFrom, ast.Await)
BUILTIN_SEQUENCES = {"tuple": ast.Tuple, "list": ast.List, "set": ast.Set}
# A name or call can lead to another, as in `def f(): x = f(); return x`.
MAX_DEPTH = 5


@on(ast.Assign)
def unbalanced_tuple_unpacking(node, module):
    target = node.targets[0]
    if not isinstance(target, (ast.Tuple, ast.List)) or any(isinstance(item, ast.Starred) for item in target.elts):
        return
    if not isinstance(node.value, (*SEQUENCES, ast.Name, ast.Attribute, ast.Call)):
        return
    inferred = infer_sequence(node.value, module)
    if inferred is None or _inside_abstract_class(node):
        return
    sequence, count = inferred
    if len(target.elts) != count:
        labels = len(target.elts)
        details = f"'{source(sequence)}'" if sequence.lineno == node.lineno else f"defined at line {sequence.lineno}"
        yield "unbalanced-tuple-unpacking", node, (
            details, labels, "" if labels == 1 else "s", count, "" if count == 1 else "s")


def infer_sequence(expression, module, depth=0):
    """The node that astroid infers an expression to and its number of items, for the cases the file decides.

    Those are a tuple, list or set literal, the builtins tuple, list and set called on one, a name with one plain
    assignment of one, `self.name` with one assignment of one in the class, a call to a function or method in
    the file with one `return` of one, and `self` in a method of a NamedTuple class.
    """
    if depth > MAX_DEPTH:
        return None
    if isinstance(expression, SEQUENCES):
        if any(isinstance(item, ast.Starred) for item in expression.elts):
            return None
        return expression, len(expression.elts)
    if isinstance(expression, ast.Name):
        if _is_named_tuple_self(expression):
            cls = scope_of(expression).parent
            return cls, _named_tuple_field_count(cls)
        return infer_sequence(_single_assigned_value(expression, module), module, depth + 1)
    if isinstance(expression, ast.Attribute):
        return infer_sequence(_instance_attribute_value(expression), module, depth + 1)
    if isinstance(expression, ast.Call):
        if is_builtin_call(expression, module, *BUILTIN_SEQUENCES):
            return _builtin_sequence(expression, module, depth)
        called = _called_definition(expression)
        if isinstance(called, ast.FunctionDef):
            return infer_sequence(_single_return_value(called), module, depth + 1)
    return None


def _builtin_sequence(call, module, depth):
    """astroid builds the tuple, list or set that tuple(), list() or set() returns when it knows the argument."""
    if call.keywords or len(call.args) > 1:
        return None
    items = []
    if call.args:
        argument = call.args[0]
        if isinstance(argument, ast.Constant) and isinstance(argument.value, str):
            items = [ast.Constant(character) for character in argument.value]
        elif isinstance(argument, ast.Dict) and None not in argument.keys:
            items = argument.keys
        else:
            inferred = infer_sequence(argument, module, depth + 1)
            if inferred is None or not isinstance(inferred[0], SEQUENCES):
                return None
            items = inferred[0].elts
    kind = BUILTIN_SEQUENCES[call.func.id]
    if kind is ast.Set:
        if not all(isinstance(item, ast.Constant) for item in items):
            return None
        unique = {}
        for item in items:
            unique.setdefault(item.value, item)
        items = list(unique.values())
    sequence = ast.Set(elts=list(items)) if kind is ast.Set else kind(elts=list(items), ctx=ast.Load())
    sequence.lineno = call.lineno
    return sequence, len(items)


def _single_assigned_value(name, module):
    """The value of the one plain assignment to a name that the name can see, or None."""
    if any(name.id in statement.names for statement in module.of_type(ast.Global, ast.Nonlocal)):
        return None
    binding = _single_binding(name)
    if binding is None:
        return None
    return _assigned_value(binding)


def _assigned_value(target):
    """The value of a plain assignment that the target is one of the targets of, or None."""
    statement = target.parent
    if isinstance(statement, ast.Assign) and any(item is target for item in statement.targets):
        return statement.value
    if isinstance(statement, ast.AnnAssign) and statement.target is target:
        return statement.value
    return None


def _single_binding(name):
    """The node that binds a name, if exactly one statement in the nearest scope that binds it does so.

    In the name's own scope, astroid only sees a binding that comes before the name.
    """
    scope = scope_of(name)
    own_scope = scope
    while scope is not None:
        bindings = _bindings(scope, name.id)
        if bindings:
            if len(bindings) != 1 or (scope is own_scope and bindings[0].lineno > name.lineno):
                return None
            return bindings[0]
        scope = scope_of(scope)
        while isinstance(scope, ast.ClassDef):
            scope = scope_of(scope)
    return None


def _bindings(scope, name):
    found = []
    if isinstance(scope, (*FUNCTIONS, ast.Lambda)):
        arguments = scope.args
        for argument in [*arguments.posonlyargs, *arguments.args, *arguments.kwonlyargs,
                         arguments.vararg, arguments.kwarg]:
            if argument is not None and argument.arg == name:
                found.append(argument)
    for node in walk_scope(scope):
        if isinstance(node, ast.Name):
            if node.id == name and not isinstance(node.ctx, ast.Load):
                found.append(node)
        elif isinstance(node, (*FUNCTIONS, ast.ClassDef)):
            if node.name == name:
                found.append(node)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            found.extend(node for alias in node.names if (alias.asname or alias.name).split(".")[0] == name)
        elif isinstance(node, (ast.ExceptHandler, ast.MatchAs, ast.MatchStar)):
            if node.name == name:
                found.append(node)
    return found


def _called_definition(call):
    """The node that defines what a call calls, for a call of a name or of a method on self, or None."""
    function = call.func
    if isinstance(function, ast.Name):
        return _single_binding(function)
    if isinstance(function, ast.Attribute) and isinstance(function.value, ast.Name):
        method = scope_of(call)
        if _is_instance_argument(function.value, method):
            return _class_method(method.parent, function.attr)
    return None


def _is_instance_argument(name, method):
    """True if a name is the first argument of the method it is in, and the method isn't static."""
    if not is_method(method) or _decorated_with(method, "staticmethod"):
        return False
    arguments = [*method.args.posonlyargs, *method.args.args]
    return bool(arguments) and arguments[0].arg == name.id and _single_binding(name) is arguments[0]


def _class_method(cls, name):
    bindings = _bindings(cls, name)
    if len(bindings) != 1 or not isinstance(bindings[0], ast.FunctionDef):
        return None
    for node in ast.walk(cls):
        if isinstance(node, ast.Attribute) and node.attr == name and not isinstance(node.ctx, ast.Load):
            return None
    return bindings[0]


def _instance_attribute_value(attribute):
    """The value of `self.name` if the class assigns it once, in one of its methods, and not in its body."""
    method = scope_of(attribute)
    if not (isinstance(attribute.value, ast.Name) and _is_instance_argument(attribute.value, method)
            and not _decorated_with(method, "classmethod")):
        return None
    cls = method.parent
    if _bindings(cls, attribute.attr):
        return None
    values = []
    for node in ast.walk(cls):
        if (isinstance(node, ast.Attribute) and node.attr == attribute.attr and not isinstance(node.ctx, ast.Load)
                and isinstance(node.value, ast.Name) and _is_instance_argument(node.value, scope_of(node))):
            values.append(_assigned_value(node))
    return values[0] if len(values) == 1 else None


def _single_return_value(function):
    returns = []
    for node in walk_scope(function):
        if isinstance(node, GENERATOR_EXPRESSIONS):
            return None
        if isinstance(node, ast.Return):
            returns.append(node)
    return returns[0].value if len(returns) == 1 else None


def _is_named_tuple_self(name):
    method = scope_of(name)
    return (is_method(method) and _is_named_tuple(method.parent) and _is_instance_argument(name, method)
            and not _decorated_with(method, "classmethod"))


def _decorated_with(function, name):
    return any(dotted_name(decorator) == name for decorator in function.decorator_list)


def _is_named_tuple(cls):
    return any(dotted_name(base) in NAMED_TUPLE_BASES for base in cls.bases)


def _named_tuple_field_count(cls):
    """astroid counts the names assigned in the class body, leaving out methods, classes and imports."""
    assigned, defined = set(), set()
    for node in walk_scope(cls):
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            assigned.add(node.id)
        elif isinstance(node, (*FUNCTIONS, ast.ClassDef)):
            defined.add(node.name)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            defined.update((alias.asname or alias.name).split(".")[0] for alias in node.names)
    return len(assigned - defined)


def _inside_abstract_class(node):
    cls = node.parent
    while cls is not None:
        if isinstance(cls, ast.ClassDef) and _is_abstract(cls):
            return True
        cls = cls.parent
    return False


def _is_abstract(cls):
    name = cls.name.lower()
    if name.endswith("mixin") or name.startswith("abstract") or name.startswith("base") or name.endswith("base"):
        return True
    if any(keyword.arg == "metaclass" and dotted_name(keyword.value) in ABSTRACT_METACLASSES
           for keyword in cls.keywords):
        return True
    for base in cls.bases:
        if isinstance(base, ast.Subscript):
            base = base.value
        if dotted_name(base) in ABSTRACT_BASES:
            return True
    return False
