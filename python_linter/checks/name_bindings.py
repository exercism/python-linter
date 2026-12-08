# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# Derived from Pylint's pylint/checkers/utils.py. See NOTICE.

"""Find where a name is bound by reading the file's own syntax, without inference."""
import ast

from ..astutils import BUILTIN_NAMES, COMPREHENSIONS, DEFINITIONS, FUNCTIONS, SCOPES, scope_of

DECLARATIONS = (ast.Global, ast.Nonlocal)


def bindings(scope, module):
    """Map each name bound directly in a scope to its binding nodes, in source order.

    A binding node is a Name, arg, import alias, definition, except handler, match pattern,
    or a Global or Nonlocal statement that hands the name to another scope.
    """
    found = getattr(scope, "_name_bindings", None)
    if found is None:
        _index_bindings(module)
        found = scope._name_bindings
    return found


def lookup(name, node, module):
    """The binding nodes for a name used at `node`, following Python's scope rules.

    An empty list means the file never binds the name where `node` can see it.
    """
    scope = scope_of(node)
    first = True
    while scope is not None:
        if first or not isinstance(scope, ast.ClassDef):
            nodes = bindings(scope, module).get(name)
            if nodes:
                if isinstance(nodes[0], ast.Global):
                    return bindings(module.tree, module).get(name, [])
                if not isinstance(nodes[0], ast.Nonlocal):
                    return nodes
        first = False
        scope = scope_of(scope)
    return []


def single_binding(name, node, module):
    """The only binding node for a name used at `node`, or None."""
    nodes = lookup(name, node, module)
    return nodes[0] if len(nodes) == 1 else None


def assigned_value(binding):
    """The value given to a name by a plain `name = value` assignment, or None."""
    if isinstance(binding, ast.Name):
        statement = binding.parent
        if isinstance(statement, ast.Assign) and len(statement.targets) == 1 and statement.targets[0] is binding:
            return statement.value
    return None


def imported_name(binding):
    """The full dotted name that an import binds, such as 'sys.exit', or None."""
    if not isinstance(binding, ast.alias):
        return None
    if isinstance(binding.parent, ast.Import):
        return binding.name if binding.asname else binding.name.split(".")[0]
    if binding.parent.level or not binding.parent.module:
        return None
    return f"{binding.parent.module}.{binding.name}"


def qualified_name(node, module):
    """The dotted name of an imported name or an attribute of one, such as 'collections.deque', or None."""
    if isinstance(node, ast.Name):
        return imported_name(single_binding(node.id, node, module))
    if isinstance(node, ast.Attribute):
        base = qualified_name(node.value, module)
        return f"{base}.{node.attr}" if base else None
    return None


def _index_bindings(module):
    """Give every scope in the file a `_name_bindings` map, in one pass over the file's binding nodes."""
    for scope in module.of_type(*SCOPES):
        scope._name_bindings = {}
    for name, node, scope in _bound_names(module):
        scope._name_bindings.setdefault(name, []).append(node)
    for scope in module.of_type(*SCOPES):
        for nodes in scope._name_bindings.values():
            nodes.sort(key=_position)


def _bound_names(module):
    global_names = {}
    for node in module.of_type(ast.Global):
        global_names.setdefault(scope_of(node), set()).update(node.names)
    for node in module.of_type(ast.Name):
        if isinstance(node.ctx, ast.Store):
            scope = _scope_of_store(node)
            yield node.id, node, scope
            if scope is not module.tree and node.id in global_names.get(scope, ()):
                yield node.id, node, module.tree
    for node in module.of_type(ast.arg):
        yield node.arg, node, node.parent.parent
    for node in module.of_type(*DEFINITIONS):
        yield node.name, node, scope_of(node)
    for node in module.of_type(ast.alias):
        if node.name != "*":
            yield (node.asname or node.name).split(".")[0], node, scope_of(node)
    for node in module.of_type(ast.ExceptHandler, ast.MatchAs, ast.MatchStar):
        if node.name:
            yield node.name, node, scope_of(node)
    for node in module.of_type(ast.MatchMapping):
        if node.rest:
            yield node.rest, node, scope_of(node)
    for node in module.of_type(*DECLARATIONS):
        scope = scope_of(node)
        for name in node.names:
            yield name, node, scope
            if isinstance(node, ast.Global) and scope is not module.tree:
                yield name, node, module.tree


def _scope_of_store(name):
    """The scope that a stored name belongs to. A walrus inside a comprehension binds in the scope around it."""
    scope = scope_of(name)
    if isinstance(name.parent, ast.NamedExpr):
        while isinstance(scope, COMPREHENSIONS):
            scope = scope_of(scope)
    return scope


def _position(node):
    """Sort a definition by where it ends. Pylint's tree adds a definition's name after the names in its body."""
    if isinstance(node, DEFINITIONS):
        return node.end_lineno, node.end_col_offset
    return node.lineno, node.col_offset


def class_member(attribute, module):
    """For `receiver.name`, where the receiver is a class in the file or an instance of one.

    Gives (the class, the member's only binding in the class body, whether the receiver is an instance),
    or None. An instance that assigns the attribute anywhere in the class gives None.
    """
    found = _class_of(attribute.value, module)
    if found is None:
        return None
    klass, is_instance = found
    members = bindings(klass, module).get(attribute.attr, ())
    if len(members) != 1 or (is_instance and _assigns_attribute(klass, attribute.attr)):
        return None
    return klass, members[0], is_instance


def _class_of(receiver, module):
    """(class, whether the receiver is an instance) for a class in the file, an instance of one, or None."""
    if isinstance(receiver, ast.Call):
        found = _class_of(receiver.func, module)
        return (found[0], True) if found and not found[1] else None
    if not isinstance(receiver, ast.Name):
        return None
    binding = single_binding(receiver.id, receiver, module)
    if isinstance(binding, ast.ClassDef):
        return binding, False
    if isinstance(binding, ast.arg):
        return _class_of_first_parameter(binding)
    value = assigned_value(binding)
    return _class_of(value, module) if isinstance(value, ast.Call) else None


def _class_of_first_parameter(parameter):
    method = parameter.parent.parent
    if not isinstance(method, FUNCTIONS) or not isinstance(method.parent, ast.ClassDef):
        return None
    positional = [*method.args.posonlyargs, *method.args.args]
    if not positional or positional[0] is not parameter:
        return None
    decorators = [getattr(decorator, "id", None) for decorator in method.decorator_list]
    if "staticmethod" in decorators:
        return None
    return method.parent, "classmethod" not in decorators


def _assigns_attribute(klass, name):
    return any(isinstance(node, ast.Attribute) and node.attr == name and not isinstance(node.ctx, ast.Load)
               for node in ast.walk(klass))


def refers_to_builtin(name, module):
    """True if a Name refers to a builtin, because no scope that can see it binds the name."""
    return isinstance(name, ast.Name) and name.id in BUILTIN_NAMES and not lookup(name.id, name, module)
