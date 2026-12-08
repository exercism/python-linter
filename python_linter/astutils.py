"""Helpers for reading the syntax tree. Every node has a `parent`, set by Module."""
import ast
import builtins

FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)
DEFINITIONS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
COMPREHENSIONS = (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)
SCOPES = (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda, *COMPREHENSIONS)
LOOPS = (ast.For, ast.AsyncFor, ast.While)
BUILTIN_NAMES = frozenset(dir(builtins))


def ancestors(node):
    node = node.parent
    while node is not None:
        yield node
        node = node.parent


def enclosing(node, *node_types):
    """The nearest ancestor of one of the given types, or None."""
    for ancestor in ancestors(node):
        if isinstance(ancestor, node_types):
            return ancestor
    return None


def scope_of(node):
    """The module, class, function, lambda or comprehension that the node is in."""
    return enclosing(node, *SCOPES)


def frame_of(node):
    """The module, class or function that the node is in."""
    return enclosing(node, ast.Module, *DEFINITIONS)


def statement_of(node):
    """The statement that the node is part of. A statement is part of itself."""
    while not isinstance(node, ast.stmt):
        node = node.parent
    return node


def block_of(statement):
    """The list of statements that holds this statement, such as an `if` body."""
    parent = statement.parent
    for field in ("body", "orelse", "finalbody", "handlers", "cases"):
        block = getattr(parent, field, None)
        if isinstance(block, list) and any(item is statement for item in block):
            return block
    return None


def next_sibling(statement):
    block = block_of(statement)
    index = next(i for i, item in enumerate(block) if item is statement)
    return block[index + 1] if index + 1 < len(block) else None


def previous_sibling(statement):
    block = block_of(statement)
    index = next(i for i, item in enumerate(block) if item is statement)
    return block[index - 1] if index else None


def walk_scope(scope):
    """Every node inside a scope, without going into nested functions, classes or lambdas."""
    stack = list(ast.iter_child_nodes(scope))
    while stack:
        node = stack.pop()
        yield node
        if not isinstance(node, (*DEFINITIONS, ast.Lambda)):
            stack.extend(ast.iter_child_nodes(node))


def docstring_node(node):
    """The string constant that is the docstring of a module, class or function, or None."""
    if node.body and isinstance(node.body[0], ast.Expr):
        value = node.body[0].value
        if isinstance(value, ast.Constant) and isinstance(value.value, str):
            return value
    return None


def dotted_name(node):
    """'a.b.c' for a name or a chain of attributes on a name, or None."""
    parts = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    if isinstance(node, ast.Name):
        parts.append(node.id)
        return ".".join(reversed(parts))
    return None


def call_name(node):
    """The dotted name of the function that a call calls, or None."""
    return dotted_name(node.func) if isinstance(node, ast.Call) else None


def decorator_names(definition):
    """The dotted name of each decorator. A decorator with arguments gives the name it calls."""
    names = []
    for decorator in definition.decorator_list:
        target = decorator.func if isinstance(decorator, ast.Call) else decorator
        names.append(dotted_name(target))
    return names


def is_method(node):
    return isinstance(node, FUNCTIONS) and isinstance(node.parent, ast.ClassDef)


def same(first, second):
    """True if two nodes are the same code."""
    return ast.dump(first) == ast.dump(second)


def source(node):
    return ast.unparse(node)


def is_builtin(name, module):
    """True if a Name node refers to a builtin. A name the file binds anywhere doesn't count."""
    return isinstance(name, ast.Name) and name.id in BUILTIN_NAMES and name.id not in module.bound_names


def is_builtin_call(node, module, *names):
    """True if the node calls one of the named builtins."""
    return (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
            and node.func.id in names and is_builtin(node.func, module))


def all_arguments(function):
    """Every parameter of a function or lambda, in order."""
    arguments = function.args
    found = [*arguments.posonlyargs, *arguments.args]
    if arguments.vararg:
        found.append(arguments.vararg)
    found.extend(arguments.kwonlyargs)
    if arguments.kwarg:
        found.append(arguments.kwarg)
    return found
