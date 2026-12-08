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


def scope_locals(scope):
    """The names that a module, class, function or lambda binds directly, as astroid's `locals` holds them.

    Names bound in nested functions, classes and lambdas, and comprehension variables, don't count.
    """
    names = set()
    if isinstance(scope, (*FUNCTIONS, ast.Lambda)):
        names.update(argument.arg for argument in all_arguments(scope))
    body = scope.body if isinstance(scope.body, list) else [scope.body]
    stack = list(body)
    while stack:
        node = stack.pop()
        if isinstance(node, DEFINITIONS):
            names.add(node.name)
            stack.extend(node.decorator_list)
            continue
        if isinstance(node, ast.Lambda):
            continue
        if isinstance(node, ast.Name):
            if not isinstance(node.ctx, ast.Load):
                names.add(node.id)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            names.update((alias.asname or alias.name).split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ExceptHandler) and node.name:
            names.add(node.name)
        elif isinstance(node, (ast.MatchAs, ast.MatchStar)) and node.name:
            names.add(node.name)
        elif isinstance(node, ast.MatchMapping) and node.rest:
            names.add(node.rest)
        if isinstance(node, COMPREHENSIONS):
            for generator in node.generators:
                stack.append(generator.iter)
                stack.extend(generator.ifs)
            stack.extend(child for child in (getattr(node, "elt", None), getattr(node, "key", None),
                                             getattr(node, "value", None)) if child is not None)
        else:
            stack.extend(ast.iter_child_nodes(node))
    return names


def is_elif(node, module):
    """True if an `if` node was written as `elif`. The ast module gives `else: if` the same tree."""
    parent = node.parent
    if not (isinstance(node, ast.If) and isinstance(parent, ast.If) and len(parent.orelse) == 1
            and parent.orelse[0] is node):
        return False
    lines = module.lines
    return node.lineno <= len(lines) and lines[node.lineno - 1].startswith("elif", node.col_offset)


def walk_in_order(node):
    """The node and everything inside it, depth first in source order, as astroid's nodes_of_class gives them."""
    stack = [node]
    while stack:
        node = stack.pop()
        yield node
        stack.extend(reversed(list(ast.iter_child_nodes(node))))


# Value kinds: a type name such as "str" or "list", "dict-instance" for a dict that astroid can't rebuild as a
# literal, or the ClassDef node for an instance of a class defined in the file.
CONSTRUCTOR_KINDS = {name: name for name in ("list", "tuple", "set", "frozenset", "str", "bytes", "int", "float",
                                              "bool", "complex", "range")}
STR_METHODS_RETURNING_STR = frozenset({
    "capitalize", "casefold", "center", "expandtabs", "format", "join", "ljust", "lower", "lstrip", "removeprefix",
    "removesuffix", "replace", "rjust", "rstrip", "strip", "swapcase", "title", "translate", "upper", "zfill"})
DICT_SUBCLASSES = frozenset({"defaultdict", "OrderedDict", "Counter"})
LITERAL_KINDS = {ast.Dict: "dict", ast.List: "list", ast.Tuple: "tuple", ast.Set: "set"}
COLLECTIONS_DICT_CALLS = frozenset(f"collections.{name}" for name in DICT_SUBCLASSES)
SLICEABLE_KINDS = frozenset({"str", "bytes", "list", "tuple"})
MAX_INFERENCE_DEPTH = 8


def infer_kind(node, module, depth=0):
    """The kind of value an expression holds, worked out from the file alone, or None if it isn't clear."""
    if depth > MAX_INFERENCE_DEPTH:
        return None
    if isinstance(node, ast.Constant):
        return type(node.value).__name__
    if type(node) in LITERAL_KINDS:
        return LITERAL_KINDS[type(node)]
    if isinstance(node, ast.Name):
        return _self_class(node, module) or _same_kind(name_values(node, module), module, depth)
    if isinstance(node, ast.Attribute):
        values = attribute_values(node, module)
        return _same_kind(values, module, depth) if values is not None else _property_kind(node, module, depth)
    if isinstance(node, ast.Call):
        return _call_kind(node, module, depth)
    if isinstance(node, ast.BinOp):
        return _binop_kind(node, module, depth)
    if isinstance(node, ast.Subscript):
        kind = infer_kind(node.value, module, depth + 1)
        return kind if kind == "str" or isinstance(node.slice, ast.Slice) and kind in SLICEABLE_KINDS else None
    return None


def _same_kind(values, module, depth):
    if not values:
        return None
    values = [element for value in values for element in _loop_values(value, module)]
    kinds = [infer_kind(value, module, depth + 1) if isinstance(value, ast.expr) else None for value in values]
    first = kinds[0]
    return first if first is not None and all(kind is first or kind == first for kind in kinds) else None


def _loop_values(value, module):
    """Like astroid, a loop variable takes each element of a literal it loops over. Other values stay as they are."""
    if not isinstance(value, ast.For):
        return [value]
    iterable = value.iter
    if isinstance(iterable, ast.Name):
        values = name_values(iterable, module)
        iterable = values[0] if values and len(values) == 1 else None
    if isinstance(iterable, ast.Constant) and isinstance(iterable.value, str):
        return [iterable]
    if isinstance(iterable, (ast.List, ast.Tuple, ast.Set)) and iterable.elts and not any(
            isinstance(element, ast.Starred) for element in iterable.elts):
        return iterable.elts
    return [None]


def _call_kind(node, module, depth):
    func = node.func
    if isinstance(func, ast.Attribute):
        receiver = infer_kind(func.value, module, depth + 1)
        if func.attr in STR_METHODS_RETURNING_STR and receiver == "str":
            return "str"
        cls = receiver if isinstance(receiver, ast.ClassDef) else class_named(func.value, module)
        if cls is not None:
            method = class_member(cls, func.attr, module)
            return _return_kind(method, module, depth) if isinstance(method, FUNCTIONS) else None
        if dotted_name(func) in COLLECTIONS_DICT_CALLS and _is_import(func.value, module):
            return "dict-instance"
        return None
    if not isinstance(func, ast.Name):
        return None
    if refers_to_builtin(func, module):
        if func.id == "dict":
            literal = not node.args or (len(node.args) == 1 and isinstance(node.args[0], ast.Dict))
            return "dict" if literal and all(keyword.arg for keyword in node.keywords) else "dict-instance"
        return CONSTRUCTOR_KINDS.get(func.id)
    definitions = name_values(func, module)
    if not definitions or len(definitions) != 1:
        return None
    definition = definitions[0]
    if isinstance(definition, ast.ClassDef):
        return definition
    if isinstance(definition, ast.ImportFrom) and definition.module == "collections" and any(
            alias.name in DICT_SUBCLASSES and (alias.asname or alias.name) == func.id for alias in definition.names):
        return "dict-instance"
    if isinstance(definition, FUNCTIONS):
        return _return_kind(definition, module, depth)
    return None


def _property_kind(node, module, depth):
    """The kind a property returns, for `instance.name` on an instance of a class defined in the file."""
    receiver = infer_kind(node.value, module, depth + 1)
    if not isinstance(receiver, ast.ClassDef):
        return None
    member = class_member(receiver, node.attr, module)
    if isinstance(member, FUNCTIONS) and "property" in decorator_names(member):
        return _return_kind(member, module, depth)
    return None


def class_named(node, module):
    """The class defined in the file that a Name refers to, or None."""
    values = name_values(node, module) if isinstance(node, ast.Name) else None
    return values[0] if values and len(values) == 1 and isinstance(values[0], ast.ClassDef) else None


def class_member(cls, name, module, seen=()):
    """The method defined as `name` in a class or, first to last, its bases defined in the file, or None."""
    for item in cls.body:
        if isinstance(item, FUNCTIONS) and item.name == name:
            return item
    for base in cls.bases:
        definition = class_named(base, module)
        if definition is not None and definition not in seen:
            member = class_member(definition, name, module, (*seen, cls))
            if member is not None:
                return member
    return None


def _is_import(name, module):
    values = name_values(name, module)
    return bool(values) and all(isinstance(value, ast.Import) for value in values)


def _return_kind(function, module, depth):
    returns = []
    for node in walk_scope(function):
        if isinstance(node, (ast.Yield, ast.YieldFrom, ast.Await)):
            return None
        if isinstance(node, ast.Return):
            returns.append(node.value if node.value is not None else ast.Constant(None))
    return _same_kind(returns, module, depth) if returns else "NoneType"


def _binop_kind(node, module, depth):
    left = infer_kind(node.left, module, depth + 1)
    right = infer_kind(node.right, module, depth + 1)
    if isinstance(node.op, ast.Add) and left == right and left in ("str", "bytes", "list", "tuple"):
        return left
    if isinstance(node.op, ast.Mult) and {left, right} in ({"str", "int"}, {"list", "int"}, {"tuple", "int"}):
        return left if right == "int" else right
    if isinstance(node.op, ast.Mod) and left == "str":
        return "str"
    return None


def name_values(name, module):
    """The values a Name read can hold: assigned expressions, or the defining class, function or import.

    Returns None if the name is a parameter, isn't bound in the file, or one of its bindings isn't a plain
    assignment. Like astroid, an assignment in the same block hides the ones before it.
    """
    scope, nested = binding_scope(name, module)
    if scope is None or isinstance(scope, COMPREHENSIONS):
        return None
    index = _binding_index(module)
    if (scope, name.id) in index.parameters:
        return _parameter_values(scope, name.id)
    return _visible_values(index[scope, name.id], None if nested else name)


def refers_to_builtin(name, module):
    """True if a Name is a builtin's name and no scope around it binds the name."""
    return isinstance(name, ast.Name) and name.id in BUILTIN_NAMES and binding_scope(name, module)[0] is None


def binding_scope(name, module):
    """The scope whose binding of the name a read of it sees, or None, and whether that scope is an outer one."""
    index = _binding_index(module)
    identifier = name.id
    scope = scope_of(name)
    nested = False
    while scope is not None:
        if not (isinstance(scope, ast.ClassDef) and nested) and (scope, identifier) in index:
            return scope, nested
        if (scope, identifier) in index.globals:
            return ((module.tree, True) if (module.tree, identifier) in index else (None, True))
        nested = True
        scope = scope_of(scope)
    return None, nested


def first_kind(node, module):
    """Like infer_kind, but a parameter with a default has the default's kind, the first value astroid infers."""
    if isinstance(node, ast.Name):
        function, _ = binding_scope(node, module)
        if (function, node.id) in _binding_index(module).parameters:
            default = _parameter_default(function, node.id)
            if default is not None:
                return infer_kind(default, module)
    return infer_kind(node, module)


def _parameter_default(function, identifier):
    arguments = function.args
    positional = [*arguments.posonlyargs, *arguments.args]
    pairs = [*zip(positional[len(positional) - len(arguments.defaults):], arguments.defaults),
             *zip(arguments.kwonlyargs, arguments.kw_defaults)]
    return next((default for argument, default in pairs if argument.arg == identifier), None)


def _self_class(name, module):
    """The class of `self`, read in a method that has it as its first parameter, or None."""
    method, _ = binding_scope(name, module)
    if not (is_method(method) and method.args.args and method.args.args[0].arg == name.id
            and not {"staticmethod", "classmethod"} & set(decorator_names(method))):
        return None
    return method.parent


def _parameter_values(function, identifier):
    """Astroid takes `*args` as a tuple and `**kwargs` as a dict. Other parameters can hold anything."""
    arguments = function.args
    if arguments.vararg is not None and arguments.vararg.arg == identifier:
        return [ast.Tuple(elts=[])]
    if arguments.kwarg is not None and arguments.kwarg.arg == identifier:
        return [ast.Dict(keys=[], values=[])]
    return None


def _visible_values(bindings, use):
    """The values of the bindings that reach `use`, or of every binding when `use` is in a nested scope."""
    position = (use.lineno, use.col_offset) if use is not None else None
    visible = []
    for binding, statement in bindings:
        if position is not None and _assigned_after(statement, use, position):
            continue
        if use is None:
            unconditional = isinstance(statement.parent, (ast.Module, *FUNCTIONS))
        else:
            unconditional = _in_block_of(statement, use)
        if unconditional:
            visible = [binding]
        else:
            visible.append(binding)
    if any(binding is None for binding in visible):
        return None
    return visible


def _assigned_after(statement, use, position):
    """True if an assignment runs after the read. An assignment's value runs before its target is bound."""
    if (statement.lineno, statement.col_offset) >= position:
        return True
    return isinstance(statement, (ast.Assign, ast.AnnAssign, ast.AugAssign)) and any(
        ancestor is statement for ancestor in ancestors(use))


def _in_block_of(statement, use):
    """True if `use` is inside the statement list that holds `statement`, after it."""
    block = block_of(statement)
    if block is None:
        return False
    node = use
    while node is not None and node.parent is not statement.parent:
        node = node.parent
    return node is not None and any(item is node for item in block)


def _binding_index(module):
    index = getattr(module.tree, "binding_index", None)
    if index is None:
        index = module.tree.binding_index = _BindingIndex(module)
    return index


class _BindingIndex(dict):
    """For each (scope, name), the bindings in source order as (value, statement) pairs.

    The value is the For node for a loop variable, and None for any other binding that isn't a plain assignment.
    """

    def __init__(self, module):
        super().__init__()
        self.parameters = set()
        self.globals = set()
        for node in module.of_type(ast.Name):
            if not isinstance(node.ctx, ast.Load):
                self._add(scope_of(node), node.id, _plain_assignment_value(node), statement_of(node))
        for node in module.of_type(ast.arg):
            self.parameters.add((node.parent.parent, node.arg))
            self.setdefault((node.parent.parent, node.arg), [])
        for node in module.of_type(*DEFINITIONS):
            self._add(scope_of(node), node.name, node, node)
        for node in module.of_type(ast.Import, ast.ImportFrom):
            for alias in node.names:
                self._add(scope_of(node), (alias.asname or alias.name).split(".")[0], node, node)
        for node in module.of_type(ast.Global):
            self.globals.update((scope_of(node), name) for name in node.names)
        for bindings in self.values():
            bindings.sort(key=lambda pair: (pair[1].lineno, pair[1].col_offset))

    def _add(self, scope, name, value, statement):
        self.setdefault((scope, name), []).append((value, statement))


def _plain_assignment_value(name):
    parent = name.parent
    if isinstance(parent, ast.For) and parent.target is name:
        return parent
    if isinstance(parent, ast.Assign) and any(target is name for target in parent.targets):
        return parent.value
    if isinstance(parent, ast.AnnAssign) and parent.value is not None:
        return parent.value
    return None


def attribute_values(node, module):
    """The values an attribute read can hold, for `self.name` in a method or `Class.name` for a class in the file.

    For `self.name` these are the values assigned to it in the class's methods, or else in the class body.
    Returns None if there are none, or one of the assignments isn't plain.
    """
    if not isinstance(node.value, ast.Name):
        return None
    cls = _self_class(node.value, module)
    if cls is None:
        definition = class_named(node.value, module)
        return _class_attribute_values(definition, node.attr) or None if definition is not None else None
    values = []
    for statement in ast.walk(cls):
        if isinstance(statement, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
            targets = statement.targets if isinstance(statement, ast.Assign) else [statement.target]
            for target in targets:
                if (isinstance(target, ast.Attribute) and target.attr == node.attr
                        and isinstance(target.value, ast.Name) and target.value.id == node.value.id):
                    values.append(statement.value if not isinstance(statement, ast.AugAssign) else None)
    values = values or _class_attribute_values(cls, node.attr)
    if not values or any(value is None for value in values):
        return None
    return values


def _class_attribute_values(cls, name):
    return [statement.value for statement in cls.body if isinstance(statement, ast.Assign)
            for target in statement.targets if isinstance(target, ast.Name) and target.id == name]


def assigned_value(name):
    """The value that a plain `name = value` statement gives a Name, the way astroid infers it, or None.

    The scope that binds the name must bind it only with such statements. With several, they must all be in
    the block of the statement that uses the name, and the last one before that statement counts.
    """
    scope = scope_of(name)
    while scope is not None:
        bindings = _bindings(scope, name.id)
        if bindings:
            break
        scope = enclosing(scope, ast.Module, *FUNCTIONS, ast.Lambda, *COMPREHENSIONS)
    else:
        return None
    if not all(isinstance(binding, ast.Name) and isinstance(binding.parent, ast.Assign)
               and binding.parent.targets == [binding] for binding in bindings):
        return None
    statements = [binding.parent for binding in bindings]
    if len(statements) == 1:
        return statements[0].value
    block = block_of(statements[0])
    if block is None or any(block_of(statement) is not block for statement in statements):
        return None
    user = next((node for node in (name, *ancestors(name)) if isinstance(node, ast.stmt) and block_of(node) is block),
                None)
    if user is None:
        return None
    earlier = [statement for statement in statements if statement.lineno < user.lineno]
    return earlier[-1].value if earlier else None


def _bindings(scope, identifier):
    """Every node that binds the name in the scope."""
    found = []
    if isinstance(scope, (*FUNCTIONS, ast.Lambda)):
        found.extend(argument for argument in all_arguments(scope) if argument.arg == identifier)
    for node in walk_scope(scope):
        if isinstance(node, ast.Name):
            if node.id == identifier and not isinstance(node.ctx, ast.Load):
                found.append(node)
        elif isinstance(node, DEFINITIONS):
            if node.name == identifier:
                found.append(node)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            found.extend(node for alias in node.names if (alias.asname or alias.name).split(".")[0] == identifier)
        elif isinstance(node, (ast.ExceptHandler, ast.MatchAs, ast.MatchStar)) and node.name == identifier:
            found.append(node)
        elif isinstance(node, (ast.Global, ast.Nonlocal)) and identifier in node.names:
            found.append(node)
    return found


def keyword_argument(call, name, module):
    """The value given for a keyword argument, directly or through `**` and a dict literal in the file, or None."""
    for keyword in call.keywords:
        if keyword.arg == name:
            return keyword.value
    for keyword in call.keywords:
        mapping = keyword.value if keyword.arg is None else None
        if isinstance(mapping, ast.Name):
            values = name_values(mapping, module)
            mapping = values[0] if values and len(values) == 1 else None
        if isinstance(mapping, ast.Dict):
            for key, value in zip(mapping.keys, mapping.values):
                if isinstance(key, ast.Constant) and key.value == name:
                    return value
    return None


def has_dict_method(receiver, name, module):
    """True if `receiver.name` is a method of a dict, or of an instance of a class in the file that defines it."""
    kind = infer_kind(receiver, module)
    if kind in ("dict", "dict-instance"):
        return True
    return isinstance(kind, ast.ClassDef) and class_member(kind, name, module) is not None
