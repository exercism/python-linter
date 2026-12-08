# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# Derived from Pylint's pylint/checkers/refactoring/refactoring_checker.py. See NOTICE.

"""What a name refers to, when the file alone says so. The refactoring checks use these in place of astroid."""
import ast

from ..astutils import DEFINITIONS, FUNCTIONS, scope_of

# `os._exit` is `posix._exit` or `nt._exit` to astroid.
MODULE_ALIASES = {"os._exit": "posix._exit"}


def bindings(module):
    """{scope: {name: [node]}} for the names each scope binds directly, in source order.

    A node is a definition, an `ast.alias` of an import, a parameter, or another node that binds the name.
    The result is kept on the tree, so the file is indexed once.
    """
    found = getattr(module.tree, "flow_bindings", None)
    if found is not None:
        return found
    found = {}
    declared = set()

    def add(scope, name, node):
        found.setdefault(scope, {}).setdefault(name, []).append(node)

    for node in module.of_type(ast.Name):
        if not isinstance(node.ctx, ast.Load):
            add(scope_of(node), node.id, node)
    for node in module.of_type(ast.arg):
        add(node.parent.parent, node.arg, node)
    for node in module.of_type(*DEFINITIONS):
        add(scope_of(node), node.name, node)
    for node in module.of_type(ast.alias):
        add(scope_of(node), (node.asname or node.name).split(".")[0], node)
    for node in module.of_type(ast.ExceptHandler, ast.MatchAs, ast.MatchStar):
        if node.name:
            add(scope_of(node), node.name, node)
    for node in module.of_type(ast.Global, ast.Nonlocal):
        declared.update((scope_of(node), name) for name in node.names)
    for scope, name in declared:
        found.get(scope, {}).pop(name, None)
    for names in found.values():
        for nodes in names.values():
            nodes.sort(key=position)
    module.tree.flow_bindings = found
    return found


def position(node):
    return getattr(node, "lineno", 0), getattr(node, "col_offset", 0)


def lookup(name_node, module):
    """The nodes that bind a Name where it is used, or None if the file doesn't bind it."""
    if name_node.id not in module.bound_names:
        return None
    scopes = bindings(module)
    scope = scope_of(name_node)
    innermost = True
    while scope is not None:
        if innermost or not isinstance(scope, ast.ClassDef):
            found = scopes.get(scope, {}).get(name_node.id)
            if found:
                return found
        innermost = False
        scope = scope_of(scope)
    return None


def single_binding(name_node, module):
    """The one node that binds a Name, or the last of several definitions of it. None if unclear."""
    found = lookup(name_node, module)
    if not found:
        return None
    if len(found) == 1 or all(isinstance(node, DEFINITIONS) for node in found):
        return found[-1]
    return None


def qualified_name(node, module):
    """'sys.exit' for `sys.exit` or an imported `exit`, 'builtins.len' for a builtin, or None.

    A definition in the file is returned as its node. A name with several meanings gives None.
    """
    found = qualified_names(node, module)
    if len(found) == 1:
        return found[0]
    if found and all(isinstance(item, DEFINITIONS) for item in found):
        return found[-1]
    return None


def qualified_names(node, module):
    """Everything that a name or attribute may refer to, as in qualified_name. Unknown meanings are left out."""
    if isinstance(node, ast.Name):
        found = lookup(node, module)
        if found is None:
            return [f"builtins.{node.id}"]
        if not all(isinstance(binding, (*DEFINITIONS, ast.alias)) for binding in found):
            return []
        names = [binding if isinstance(binding, DEFINITIONS) else imported_name(binding) for binding in found]
        return [name for name in names if name is not None]
    if isinstance(node, ast.Attribute):
        names = []
        for base in qualified_names(node.value, module):
            if isinstance(base, str) and not base.startswith("builtins."):
                name = f"{base}.{node.attr}"
                names.append(MODULE_ALIASES.get(name, name))
        return names
    return []


def imported_name(alias):
    statement = alias.parent
    if isinstance(statement, ast.ImportFrom):
        if statement.level:
            return None
        name = f"{statement.module}.{alias.name}"
        return MODULE_ALIASES.get(name, name)
    return alias.name if alias.asname else alias.name.split(".")[0]


def local_class(node, module):
    """The class defined in the file that a Name refers to, or None."""
    binding = single_binding(node, module) if isinstance(node, ast.Name) else None
    return binding if isinstance(binding, ast.ClassDef) else None


def class_ancestors(class_node, module, seen=None):
    """The qualified names of a class's bases, and those of its bases defined in the file, recursively."""
    seen = seen if seen is not None else set()
    names = set()
    for base in class_node.bases:
        resolved = qualified_name(base, module)
        if isinstance(resolved, ast.ClassDef):
            if resolved not in seen:
                seen.add(resolved)
                names.add(resolved.name)
                names |= class_ancestors(resolved, module, seen)
        elif isinstance(resolved, str):
            names.add(resolved)
    return names


def method_of(class_node, name):
    """The last method with this name in the class body, or None."""
    found = [node for node in class_node.body if isinstance(node, FUNCTIONS) and node.name == name]
    return found[-1] if found else None


def try_wrapper(node):
    """The nearest `try` or `except` that the node is in, crossing function boundaries as Pylint does."""
    while node.parent is not None and not isinstance(node.parent, (ast.Try, ast.ExceptHandler)):
        node = node.parent
    return node.parent


def exception_handlers(node, name):
    """The handlers of the `try` that the node is in that name the exception class, as Pylint finds them."""
    wrapper = try_wrapper(node)
    if not isinstance(wrapper, ast.Try):
        return []
    return [handler for handler in wrapper.handlers if handler.type is not None and any(
        isinstance(item, ast.Name) and item.id == name for item in ast.walk(handler.type))]


def assigned_value(name_node, module):
    """The value in the last `name = value` before a Name, if plain assignments are all that bind the name."""
    found = lookup(name_node, module)
    if not found or not all(isinstance(binding, ast.Name) and isinstance(binding.parent, ast.Assign)
                            and binding.parent.targets == [binding] for binding in found):
        return None
    earlier = [binding for binding in found if position(binding) < position(name_node)]
    return earlier[-1].parent.value if earlier else None
