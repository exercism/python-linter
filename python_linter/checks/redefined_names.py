# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# Derived from Pylint's pylint/checkers/variables.py and pylint/checkers/utils.py. See NOTICE.

"""Names that hide a module-level name or a builtin."""
import ast
from collections import defaultdict, namedtuple

from ..astutils import BUILTIN_NAMES, FUNCTIONS, all_arguments, ancestors, enclosing, frame_of, scope_of
from ..config import DUMMY_VARIABLES, IGNORED_ARGUMENT_NAMES, REDEFINING_BUILTINS_MODULES
from ..registry import on

# Pylint's is_builtin also counts __builtins__, which isn't in dir(builtins).
BUILTINS = BUILTIN_NAMES | {"__builtins__"}
# astroid's module model gives every module these attributes. `global __file__` followed by an assignment
# redefines one of them.
MODULE_SPECIAL_ATTRIBUTES = frozenset({
    "__path__", "__name__", "__doc__", "__file__", "__dict__", "__package__", "__spec__", "__loader__", "__cached__",
})
FRAMES = (ast.Module, ast.ClassDef, ast.Lambda, *FUNCTIONS)
TYPE_PARAMETERS = (ast.TypeVar, ast.ParamSpec, ast.TypeVarTuple)

# One way a scope binds a name, as astroid records it in the scope's `locals`.
# `kind` is "name" (an assignment, deletion, match capture or type parameter), "argument", "varargs"
# (astroid records *args and **kwargs as the whole argument list), "handler" (`except ... as name`),
# "import", "import-from", "function" or "class".
# `line` is where Pylint reports a finding about the binding, and `from_line` is astroid's fromlineno,
# which Pylint quotes as the line of an outer definition.
Binding = namedtuple("Binding", "kind node line from_line")


@on(ast.Module)
def redefined_names(node, module):
    scopes = scope_bindings(module)
    globals_ = scopes.get(node, {})
    yield from redefined_module_builtins(globals_)
    for function in module.of_type(*FUNCTIONS):
        yield from redefined_in_function(function, scopes, globals_)
    for statement in module.of_type(ast.Global):
        yield from redefined_special_attribute(statement, globals_)


@on(ast.ExceptHandler)
def redefined_except_name(node, module):
    """An `except ... as name` inside the handler of an outer `except ... as name` with the same name."""
    if not node.name:
        return
    outer = [ancestor for ancestor in ancestors(node) if isinstance(ancestor, ast.ExceptHandler) and ancestor.name]
    for handler in reversed(outer):
        if handler.name == node.name:
            yield "redefined-outer-name", node, (node.name, handler.lineno)
            return


def redefined_module_builtins(globals_):
    for name, bindings in globals_.items():
        if name in BUILTINS and name != "__doc__" and not _from_redefining_module(bindings[0]):
            yield "redefined-builtin", (bindings[0].line, bindings[0].node.col_offset), name


def redefined_in_function(function, scopes, globals_):
    for name, bindings in scopes.get(function, {}).items():
        binding = bindings[0]
        where = (binding.line, binding.node.col_offset)
        if name in globals_:
            definitions = globals_[name]
            if _hides_outer_definition(definitions, globals_) and not _ignored(binding, name):
                yield "redefined-outer-name", where, (name, definitions[0].from_line)
        elif (name in BUILTINS and not _from_redefining_module(binding)
                and not _keeps_overridden_argument(function, binding, name, scopes, globals_)):
            yield "redefined-builtin", where, name


def redefined_special_attribute(statement, globals_):
    """`global __file__` in a function that then assigns it."""
    scope = scope_of(statement)
    if isinstance(scope, ast.Module):
        return
    for name in statement.names:
        if name not in MODULE_SPECIAL_ATTRIBUTES or not _reassigned_after(statement, name, scope):
            continue
        for binding in globals_.get(name, ()):
            if binding.kind in ("name", "handler"):
                yield "redefined-builtin", statement, name
                break
            if _at_module_level(binding):
                break


def _at_module_level(binding):
    if binding.kind in ("function", "class"):
        return isinstance(binding.node.parent, ast.Module)
    return isinstance(frame_of(binding.node), ast.Module)


def _hides_outer_definition(definitions, globals_):
    first = definitions[0]
    if first.kind == "import-from" and first.node.module == "__future__":
        return False
    if first.kind == "handler":
        return False
    return not any(_in_type_checking_block(binding.node, globals_) for binding in definitions)


def _ignored(binding, name):
    pattern = IGNORED_ARGUMENT_NAMES if binding.kind in ("argument", "varargs") else DUMMY_VARIABLES
    return pattern.match(name)


def _from_redefining_module(binding):
    return binding.kind == "import-from" and binding.node.module in REDEFINING_BUILTINS_MODULES


def _keeps_overridden_argument(function, binding, name, scopes, globals_):
    """True if a method's argument keeps the name of the same argument in the method it overrides."""
    if binding.kind != "argument" or not isinstance(function.parent, ast.ClassDef):
        return False
    overridden = _overridden_method(function.parent, function.name, scopes, globals_)
    if overridden is None:
        return False
    names = {argument.arg for argument in all_arguments(overridden)}
    return name in names and name not in {argument.arg for argument in overridden.args.posonlyargs}


def _overridden_method(cls, name, scopes, globals_):
    for ancestor in _mro(cls, globals_)[1:]:
        bindings = scopes.get(ancestor, {}).get(name)
        if bindings:
            first = bindings[0].node
            return first if isinstance(first, FUNCTIONS) else None
    return None


def _mro(cls, globals_, seen=()):
    """The C3 linearisation of a class and the bases that resolve to classes defined at the top of the file."""
    if cls in seen:
        return [cls]
    sequences = [_mro(base, globals_, (*seen, cls)) for base in _base_classes(cls, globals_)]
    sequences.append(_base_classes(cls, globals_))
    result = [cls]
    while any(sequences):
        sequences = [sequence for sequence in sequences if sequence]
        for sequence in sequences:
            head = sequence[0]
            if not any(head in other[1:] for other in sequences):
                break
        else:
            return result
        result.append(head)
        sequences = [sequence[1:] if sequence[0] is head else sequence for sequence in sequences]
    return result


def _base_classes(cls, globals_):
    bases = []
    for base in cls.bases:
        bindings = globals_.get(base.id, ()) if isinstance(base, ast.Name) else ()
        if len(bindings) == 1 and bindings[0].kind == "class":
            bases.append(bindings[0].node)
    return bases


def _in_type_checking_block(node, globals_):
    for ancestor in ancestors(node):
        if not isinstance(ancestor, ast.If):
            continue
        test = ancestor.test
        if isinstance(test, ast.Name) and test.id == "TYPE_CHECKING":
            bindings = globals_.get("TYPE_CHECKING")
            if not bindings:
                return False
            if _imports_from_typing(bindings[0]) or _assigns_false(bindings):
                return True
        elif isinstance(test, ast.Attribute) and test.attr == "TYPE_CHECKING" and isinstance(test.value, ast.Name):
            bindings = globals_.get(test.value.id, ())
            if len(bindings) == 1 and _imports_typing_as(bindings[0], test.value.id):
                return True
    return False


def _imports_from_typing(binding):
    return binding.kind == "import-from" and binding.node.module == "typing"


def _assigns_false(bindings):
    if len(bindings) != 1 or bindings[0].kind != "name":
        return False
    statement = bindings[0].node.parent
    return (isinstance(statement, ast.Assign) and isinstance(statement.value, ast.Constant)
            and statement.value.value is False)


def _imports_typing_as(binding, name):
    return binding.kind == "import" and any(
        alias.name == "typing" and (alias.asname or alias.name) == name for alias in binding.node.names)


def _reassigned_after(statement, name, scope):
    for node in ast.walk(scope):
        if getattr(node, "lineno", 0) <= statement.lineno:
            continue
        if isinstance(node, ast.Name) and node.id == name and not isinstance(node.ctx, ast.Load):
            if scope_of(node) is scope:
                return True
        elif isinstance(node, (*FUNCTIONS, ast.ClassDef)) and node.name == name and scope_of(node) is scope:
            return True
    return False


def scope_bindings(module):
    """Map each scope node to its bindings, {name: [Binding, ...]}, in the order astroid records them."""
    scopes = defaultdict(lambda: defaultdict(list))
    declared_global = _declared_globals(module)
    root = module.tree

    def bind(scope, name, kind, node, line=None, from_line=None, redirect=True):
        if redirect:
            function = enclosing(node, *FUNCTIONS)
            if function is not None and name in declared_global.get(function, ()):
                scope = root
        line = node.lineno if line is None else line
        scopes[scope][name].append(Binding(kind, node, line, line if from_line is None else from_line))

    for node in module.of_type(ast.Name):
        if not isinstance(node.ctx, ast.Load):
            parent = node.parent
            if isinstance(parent, ast.NamedExpr) and parent.target is node:
                bind(_walrus_frame(parent), node.id, "name", node)
            else:
                bind(scope_of(node), node.id, "name", node)
    for node in module.of_type(ast.arguments):
        function = node.parent
        for argument in [*node.posonlyargs, *node.args, *node.kwonlyargs]:
            bind(function, argument.arg, "argument", argument, redirect=False)
        for argument in (node.vararg, node.kwarg):
            if argument is not None:
                line = min(item.lineno for item in all_arguments(function))
                bind(function, argument.arg, "varargs", argument, line=line, redirect=False)
    for node in module.of_type(ast.ExceptHandler):
        if node.name:
            bind(scope_of(node), node.name, "handler", node)
    for node in module.of_type(ast.MatchAs, ast.MatchStar):
        if node.name:
            bind(scope_of(node), node.name, "name", node)
    for node in module.of_type(ast.MatchMapping):
        if node.rest:
            bind(scope_of(node), node.rest, "name", node)
    for node in module.of_type(*TYPE_PARAMETERS):
        bind(scope_of(node), node.name, "name", node)
    for node in module.of_type(ast.Import):
        for alias in node.names:
            bind(scope_of(node), (alias.asname or alias.name).split(".")[0], "import", node)
    for node in module.of_type(ast.ImportFrom):
        for alias in node.names:
            if alias.name != "*":
                bind(scope_of(node), alias.asname or alias.name, "import-from", node)
    for node in module.of_type(*FUNCTIONS):
        bind(scope_of(node), node.name, "function", node, from_line=_function_from_line(node), redirect=False)
    for node in module.of_type(ast.ClassDef):
        bind(scope_of(node), node.name, "class", node, redirect=False)

    for names in scopes.values():
        for bindings in names.values():
            bindings.sort(key=_visit_order)
    return scopes


def _visit_order(binding):
    """astroid adds `from` imports last and then sorts the list by line, so they come after a binding on their line."""
    return binding.from_line, binding.kind == "import-from", binding.node.col_offset


def _declared_globals(module):
    """The names each function declares global. astroid applies a class body's `global` to the enclosing function."""
    declared = defaultdict(set)
    for statement in module.of_type(ast.Global):
        function = enclosing(statement, *FUNCTIONS)
        if function is not None:
            declared[function].update(statement.names)
    return declared


def _walrus_frame(named):
    """astroid binds `(name := value)` in the enclosing module, class, function or lambda.

    In a default value or keyword argument it skips one more level, so `def f(a=(b := 1))` binds b outside f.
    """
    parent = named.parent
    start = parent.parent if isinstance(parent, (ast.arguments, ast.keyword, ast.comprehension)) else named
    return enclosing(start, *FRAMES)


def _function_from_line(function):
    """astroid's fromlineno for a function: the first decorator's line plus the lines the decorators span."""
    if not function.decorator_list:
        return function.lineno
    first = function.decorator_list[0].lineno
    return first + sum(decorator.end_lineno - decorator.lineno + 1 for decorator in function.decorator_list)
