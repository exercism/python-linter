"""What an expression refers to, judging only from the syntax of this file."""
import ast
import builtins
import types

from .astutils import (
    COMPREHENSIONS, FUNCTIONS, LOOPS, SCOPES, ancestors, is_builtin, is_builtin_call, scope_of as enclosing_scope,
    statement_of, walk_scope,
)

MAX_DEPTH = 8
NO_BINDINGS = {}
LITERAL_TYPES = {
    ast.List: list, ast.Tuple: tuple, ast.Dict: dict, ast.Set: set, ast.JoinedStr: str,
    ast.ListComp: list, ast.SetComp: set, ast.DictComp: dict, ast.GeneratorExp: types.GeneratorType,
}
BUILTIN_TYPES = frozenset({
    list, tuple, dict, set, frozenset, str, bytes, bytearray, int, float, complex, bool, range, slice,
})
PROPERTY_DECORATORS = frozenset({"property", "functools.cached_property", "cached_property"})
ACCESSOR_DECORATORS = (".setter", ".getter", ".deleter")


def resolve(expr, module):
    """Follow names to their definition or assigned value.

    Gives a def, class or value node, an ast.arg for a parameter, or None if the name has no single binding.
    """
    for _ in range(MAX_DEPTH):
        if not isinstance(expr, ast.Name):
            return expr
        found = binding(expr, module)
        if found is None:
            return None
        kind, expr = found
        if kind == "arg":
            return expr
    return None


def instance_type(expr, module, depth=0):
    """The class of the value an expression gives: a ClassDef from this file, a builtin type, or None."""
    value = resolve(expr, module)
    if isinstance(value, ast.Constant):
        return type(value.value)
    if type(value) in LITERAL_TYPES:
        return LITERAL_TYPES[type(value)]
    if isinstance(value, ast.arg):
        return self_class(value)
    if isinstance(value, ast.Attribute):
        return property_type(value, module, depth)
    if isinstance(value, ast.Call):
        func = value.func
        if isinstance(func, ast.Name) and is_builtin(func, module):
            kind = getattr(builtins, func.id)
            return kind if kind in BUILTIN_TYPES else None
        called = resolve(func, module)
        if isinstance(called, ast.ClassDef) and is_plain_class(called, module):
            return called
        if isinstance(called, FUNCTIONS) and not isinstance(called.parent, ast.ClassDef):
            return result_type(called, module, depth + 1)
    return None


def property_type(attribute, module, depth):
    """The class of what a property gives, for a property of a class from this file."""
    cls = instance_type(attribute.value, module, depth + 1)
    members = class_member(cls, attribute.attr, module) if isinstance(cls, ast.ClassDef) else None
    if not isinstance(members, list) or len(members) != 1 or members[0][0] != "definition":
        return None
    function = members[0][1]
    decorators = [ast.unparse(decorator) for decorator in function.decorator_list]
    if decorators != ["property"] or instance_attribute_values(cls, attribute.attr, module) != []:
        return None
    return returned_type(function, module, depth + 1)


def result_type(function, module, depth=0):
    """The class of what calling a function from this file gives, or None if that isn't clear."""
    if isinstance(function, ast.AsyncFunctionDef) or function.decorator_list:
        return None
    return returned_type(function, module, depth)


def returned_type(function, module, depth):
    """The class of what a function's body returns, or None if that isn't clear.

    A generator function gives GeneratorType, and a function with no return statement gives NoneType.
    """
    if depth > MAX_DEPTH:
        return None
    values = []
    for node in walk_scope(function):
        if isinstance(node, (ast.Yield, ast.YieldFrom)):
            return types.GeneratorType
        if isinstance(node, ast.Return):
            values.append(node.value)
    if not values:
        ends_normally = not function.returns and not isinstance(function.body[-1], ast.Raise)
        return type(None) if ends_normally else None
    kinds = {type(None) if value is None else instance_type(value, module, depth) for value in values}
    return kinds.pop() if len(kinds) == 1 else None


def is_plain_class(cls, module):
    """True if calling the class gives an instance of it.

    The class has no decorators, and any metaclass is a class from this file that doesn't define `__call__`.
    """
    if cls.decorator_list:
        return False
    for keyword in cls.keywords:
        meta = resolve(keyword.value, module) if keyword.arg == "metaclass" else None
        classes = lineage(meta, module) if isinstance(meta, ast.ClassDef) else None
        if classes is None or any(not isinstance(klass, type) and "__call__" in scope_bindings(klass, module)
                                  for klass in classes):
            return False
    return True


def self_class(arg):
    """The class of a method's `self` parameter, or None for any other parameter."""
    function = arg.parent.parent
    if not isinstance(function, FUNCTIONS) or not isinstance(function.parent, ast.ClassDef):
        return None
    positional = [*function.args.posonlyargs, *function.args.args]
    if not positional or positional[0] is not arg or arg.arg != "self":
        return None
    for decorator in function.decorator_list:
        name = ast.unparse(decorator)
        if name not in PROPERTY_DECORATORS and not name.endswith(ACCESSOR_DECORATORS):
            return None
    return function.parent


def instance_owner(expr, module):
    """The class from this file of the instance an expression gives, and True if it is a `super()` proxy."""
    if is_builtin_call(expr, module, "super"):
        if len(expr.args) == 2:
            return class_of(expr.args[0], module), True
        method = enclosing_scope(expr)
        if not expr.args and isinstance(method, FUNCTIONS) and isinstance(method.parent, ast.ClassDef):
            return method.parent, True
        return None, True
    cls = instance_type(expr, module)
    return (cls if isinstance(cls, ast.ClassDef) else None), False


def class_of(expr, module):
    """The class from this file that an expression names, including `cls` in a classmethod and `type(self)`."""
    if is_builtin_call(expr, module, "type") and len(expr.args) == 1:
        cls = instance_type(expr.args[0], module)
        return cls if isinstance(cls, ast.ClassDef) else None
    value = resolve(expr, module)
    if isinstance(value, ast.arg):
        function = value.parent.parent
        decorators = [ast.unparse(decorator) for decorator in getattr(function, "decorator_list", ())]
        in_class = isinstance(function.parent, ast.ClassDef)
        if in_class and decorators == ["classmethod"] and function.args.args[:1] == [value]:
            value = function.parent
    return value if isinstance(value, ast.ClassDef) and is_plain_class(value, module) else None


def lineage(cls, module):
    """The class and its bases, each a ClassDef from this file or a builtin type. None if a base is unknown."""
    found, pending = [], [cls]
    while pending:
        klass = pending.pop(0)
        if any(klass is seen for seen in found):
            continue
        found.append(klass)
        if isinstance(klass, type):
            continue
        if len(found) > MAX_DEPTH:
            return None
        for base in klass.bases:
            builtin = getattr(builtins, base.id) if is_builtin(base, module) else None
            if isinstance(builtin, type):
                pending.append(builtin)
                continue
            resolved = resolve(base, module)
            if not isinstance(resolved, ast.ClassDef) or resolved is cls:
                return None
            pending.append(resolved)
    return found


def class_member(cls, name, module, inherited=False):
    """Where the class or its bases bind `name`. With inherited=True, only the bases count, as for `super()`.

    Gives the binding entries from the first class in this file that binds it, a builtin type that has it,
    [] if no class binds it, or None if a base is unknown.
    """
    classes = lineage(cls, module)
    if classes is None:
        return None
    for klass in classes[1:] if inherited else classes:
        if isinstance(klass, type):
            if klass is not object and name in vars(klass):
                return klass
        elif name in scope_bindings(klass, module):
            return scope_bindings(klass, module)[name]
    return []


def instance_attribute_values(cls, attr, module):
    """The values assigned to `self.attr` in the class's methods, or None if it is set any other way."""
    values = []
    for node in module.of_type(ast.Attribute):
        if node.attr != attr or isinstance(node.ctx, ast.Load):
            continue
        assign = node.parent
        if not (isinstance(assign, ast.Assign) and len(assign.targets) == 1 and assign.targets[0] is node):
            return None
        owner = resolve(node.value, module) if isinstance(node.value, ast.Name) else None
        if not isinstance(owner, ast.arg) or self_class(owner) is not cls:
            return None
        values.append(assign.value)
    return values


def binding(name, module):
    """The one (kind, node) pair that binds a Name where it is read, or None."""
    if name.id not in module.bound_names:
        return None
    scope, inner = owning_scope(name), True
    while scope is not None:
        if inner or not isinstance(scope, ast.ClassDef):
            found = scope_bindings(scope, module).get(name.id)
            if found:
                return choose(found, name, scope) if inner else only(found)
        inner = False
        scope = owning_scope(scope)
    return None


def choose(found, name, scope):
    """Pick the binding that reaches a read in the same scope, as astroid's lookup does."""
    position = (name.lineno, name.col_offset)
    if any(entry_position >= position for _, _, entry_position in found) and in_loop(name, scope):
        return None
    before = [entry for entry in found if entry[2] < position]
    if not before:
        return None
    kind, node, _ = before[-1]
    if len(before) > 1 and statement_of(node).parent is not scope:
        return None
    return (kind, node) if kind != "other" else None


def only(found):
    if len(found) != 1 or found[0][0] == "other":
        return None
    kind, node, _ = found[0]
    return kind, node


def in_loop(node, scope):
    node = node.parent
    while node is not scope:
        if isinstance(node, LOOPS):
            return True
        node = node.parent
    return False


def owning_scope(node):
    """The scope where a name read at this node is looked up first."""
    previous, child, parent = None, node, node.parent
    while parent is not None:
        if isinstance(parent, SCOPES) and in_scope_body(parent, child, previous):
            return parent
        previous, child, parent = child, parent, parent.parent
    return None


def in_scope_body(scope, child, previous):
    """True unless the child is a part that runs outside the scope, such as a default value or decorator."""
    if isinstance(scope, (*FUNCTIONS, ast.ClassDef)):
        return isinstance(child, ast.stmt)
    if isinstance(scope, ast.Lambda):
        return child is scope.body
    if isinstance(scope, COMPREHENSIONS):
        return not (child is scope.generators[0] and previous is child.iter)
    return True


def scope_bindings(scope, module):
    """Every binding in a scope, as name -> [(kind, node, position)] in source order.

    The kind is "value" for `name = value` (the node is the value), "definition" for a def or class, "arg"
    for a parameter and "other" for any other binding.
    """
    tables = getattr(module.tree, "binding_tables", None)
    if tables is None:
        tables = module.tree.binding_tables = collect_bindings(module)
    return tables.get(id(scope), NO_BINDINGS)


def collect_bindings(module):
    """The binding table of every scope in the file, keyed by the id of the scope node."""
    tables = {}

    def add(scope, name, kind, node, position=None):
        entries = tables.setdefault(id(scope), {}).setdefault(name, [])
        entries.append((kind, node, position or (node.lineno, node.col_offset)))

    for node in module.of_type(ast.Name):
        if not isinstance(node.ctx, ast.Load):
            add_name(walrus_scope(node), node, add)
    for node in module.of_type(*FUNCTIONS, ast.ClassDef):
        add(owning_scope(node), node.name, "definition", node)
    for node in module.of_type(ast.arg):
        function = node.parent.parent
        named = node is not function.args.vararg and node is not function.args.kwarg
        add(function, node.arg, "arg" if named else "other", node)
    for node in module.of_type(ast.Import, ast.ImportFrom):
        for alias in node.names:
            add(owning_scope(node), (alias.asname or alias.name).split(".")[0], "other", node)
    for node in module.of_type(ast.ExceptHandler, ast.MatchAs, ast.MatchStar):
        if node.name:
            add(owning_scope(node), node.name, "other", node)
    for node in module.of_type(ast.MatchMapping):
        if node.rest:
            add(owning_scope(node), node.rest, "other", node)
    for declaration in module.of_type(ast.Global, ast.Nonlocal):
        scopes = [module.tree] if isinstance(declaration, ast.Global) else ancestors(declaration)
        for scope in scopes:
            if isinstance(scope, (ast.Module, *FUNCTIONS)):
                for name in declaration.names:
                    add(scope, name, "other", declaration, (0, 0))
    for table in tables.values():
        for entries in table.values():
            entries.sort(key=lambda entry: entry[2])
    return tables


def walrus_scope(name):
    """The scope a name is bound in. A walrus in a comprehension binds in the scope around the comprehension."""
    scope = owning_scope(name)
    if isinstance(name.parent, ast.NamedExpr):
        while isinstance(scope, COMPREHENSIONS):
            scope = owning_scope(scope)
    return scope


def add_name(scope, node, add):
    parent = node.parent
    if isinstance(parent, ast.Assign) and any(target is node for target in parent.targets):
        add(scope, node.id, "value", parent.value, (parent.end_lineno, parent.end_col_offset))
    elif isinstance(parent, (ast.AnnAssign, ast.NamedExpr)) and parent.target is node and parent.value is not None:
        add(scope, node.id, "value", parent.value, (parent.end_lineno, parent.end_col_offset))
    else:
        add(scope, node.id, "other", node)

