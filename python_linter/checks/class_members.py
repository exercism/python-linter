# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# Derived from Pylint's pylint/checkers/classes/class_checker.py and astroid's FunctionDef and ClassDef. See NOTICE.

"""What a class's methods and instance attributes are, read from the syntax of one file."""
import ast
from collections import defaultdict
from weakref import WeakKeyDictionary

from ..astutils import FUNCTIONS, dotted_name, scope_of, walk_scope
from .class_info import imports, is_metaclass, local_class

DESCRIPTORS = ("classmethod", "staticmethod")
IMPLICIT_CLASSMETHODS = frozenset({"__new__", "__init_subclass__", "__class_getitem__"})
DESCRIPTOR_DECORATORS = {"abc.abstractclassmethod": "classmethod", "abc.abstractstaticmethod": "staticmethod"}

_CLASS_NAMES = WeakKeyDictionary()
_FILES = WeakKeyDictionary()


def method_type(function, module):
    """'function', 'method', 'classmethod' or 'staticmethod', as astroid's FunctionDef.type decides it."""
    for decorator in function.decorator_list:
        kind = _descriptor(decorator, module)
        if kind:
            return kind
    if owner_class(function) is None:
        return "function"
    wrapped = _wrapped_methods(module).get(function)
    if wrapped:
        return wrapped
    if function.name in IMPLICIT_CLASSMETHODS:
        return "classmethod"
    return "method"


def _descriptor(decorator, module):
    """'classmethod' or 'staticmethod' if the decorator makes one, else None."""
    if isinstance(decorator, ast.Name):
        if decorator.id in DESCRIPTORS:
            return decorator.id
        return _descriptor_aliases(module).get(decorator.id)
    name = dotted_name(decorator)
    if name in ("builtins.classmethod", "builtins.staticmethod"):
        return decorator.attr
    head, _, rest = (name or "").partition(".")
    imported = imports(module).get(head)
    return DESCRIPTOR_DECORATORS.get(f"{imported}.{rest}") if imported else None


def owner_class(function):
    """The class whose body defines the function, which astroid then calls a method, or None."""
    node = function.parent
    while not isinstance(node, (ast.ClassDef, *FUNCTIONS, ast.Lambda, ast.Module)):
        node = node.parent
    return node if isinstance(node, ast.ClassDef) else None


def first_parameter(function):
    """The name of the first positional parameter, or None."""
    arguments = function.args
    if arguments.posonlyargs:
        return arguments.posonlyargs[0].arg
    return arguments.args[0].arg if arguments.args else None


def class_names(klass):
    """Each name bound in the class body, with the node that binds it first (astroid's `locals`)."""
    return _index_class(klass)[0]


def own_methods(klass):
    """The class's methods by name: names whose first binding in the class body is a function."""
    return _index_class(klass)[1]


def instance_attributes(klass, module):
    """{name: [Attribute nodes]} for every assignment to an attribute of an instance of the class, in source order.

    That is `self.name = ...` in the class's methods, and `instance.name = ...` after `instance = Klass()`.
    """
    return _instance_attributes(module).get(klass, {})


def _index_class(klass):
    cached = _CLASS_NAMES.get(klass)
    if cached is None:
        bindings = []
        stack = list(klass.body)
        while stack:
            node = stack.pop()
            if isinstance(node, (*FUNCTIONS, ast.ClassDef)):
                bindings.append((node.lineno, node.col_offset, node.name, node))
                stack.extend(node.decorator_list)
                continue
            if isinstance(node, (ast.Lambda, ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
                continue
            if isinstance(node, ast.Name) and not isinstance(node.ctx, ast.Load):
                bindings.append((node.lineno, node.col_offset, node.id, node))
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                for alias in node.names:
                    bound = (alias.asname or alias.name).split(".")[0]
                    bindings.append((node.lineno, node.col_offset, bound, node))
            stack.extend(ast.iter_child_nodes(node))
        names = {}
        for _, _, name, node in sorted(bindings, key=lambda binding: binding[:2]):
            names.setdefault(name, node)
        methods = {name: node for name, node in names.items() if isinstance(node, FUNCTIONS)}
        cached = _CLASS_NAMES[klass] = (names, methods)
    return cached


def _per_file(compute):
    """Work out a fact about a file once, the first time a check asks for it."""
    def cached(module):
        facts = _FILES.setdefault(module, {})
        if compute not in facts:
            facts[compute] = compute(module)
        return facts[compute]
    return cached


@_per_file
def _descriptor_aliases(module):
    """Module names that stand for staticmethod or classmethod.

    For example `STATIC = staticmethod`, or a function that returns `staticmethod(function)`.
    """
    found = {}
    for statement in module.tree.body:
        if isinstance(statement, ast.Assign) and isinstance(statement.value, ast.Name):
            kind = statement.value.id
            names = [target.id for target in statement.targets if isinstance(target, ast.Name)]
        elif isinstance(statement, FUNCTIONS):
            calls = [child.value for child in walk_scope(statement) if isinstance(child, ast.Return)]
            kinds = {call.func.id for call in calls
                     if isinstance(call, ast.Call) and isinstance(call.func, ast.Name)}
            kind = kinds.pop() if len(kinds) == 1 and len(calls) == 1 else None
            names = [statement.name]
        else:
            continue
        if kind in DESCRIPTORS:
            found.update(dict.fromkeys(names, kind))
    return found


@_per_file
def _wrapped_methods(module):
    """Methods turned into class or static methods by `name = staticmethod(name)` in the class body."""
    found = {}
    for klass in module.of_type(ast.ClassDef):
        for statement in klass.body:
            if not (isinstance(statement, ast.Assign) and isinstance(statement.value, ast.Call)):
                continue
            call = statement.value
            if isinstance(call.func, ast.Name) and call.func.id in DESCRIPTORS and call.args:
                method = own_methods(klass).get(getattr(call.args[0], "id", None))
                if method is not None:
                    found[method] = call.func.id
    return found


@_per_file
def _instance_attributes(module):
    found = defaultdict(lambda: defaultdict(list))
    for node in module.of_type(ast.Attribute):
        if isinstance(node.ctx, ast.Store) and isinstance(node.value, ast.Name):
            klass = _instance_class(node.value, module)
            if klass is not None:
                found[klass][node.attr].append(node)
    for attributes in found.values():
        for nodes in attributes.values():
            nodes.sort(key=lambda node: (node.lineno, node.col_offset))
    return found


def _instance_class(name, module):
    """The class of this file that the name holds an instance of, or None.

    The name is `self` in a method, or a variable assigned once from a call such as `Klass()` or `cls()`.
    """
    method = _binding_function(name)
    if method is not None:
        klass = owner_class(method)
        if (klass is None or first_parameter(method) != name.id or method_type(method, module) != "method"
                or is_metaclass(klass, module)):
            return None
        return klass
    scope = scope_of(name)
    bindings = [node for node in walk_scope(scope)
                if isinstance(node, ast.Name) and node.id == name.id and not isinstance(node.ctx, ast.Load)]
    if len(bindings) != 1 or not isinstance(bindings[0].parent, ast.Assign):
        return None
    call = bindings[0].parent.value
    if not (isinstance(call, ast.Call) and isinstance(call.func, ast.Name)):
        return None
    if isinstance(scope, FUNCTIONS) and call.func.id == first_parameter(scope):
        klass = owner_class(scope)
        return klass if klass is not None and method_type(scope, module) == "classmethod" else None
    return local_class(call.func.id, bindings[0].parent, module) or None


def _binding_function(name):
    """The innermost function or lambda that has the name as a parameter, or None."""
    node = name.parent
    while node is not None:
        if isinstance(node, (*FUNCTIONS, ast.Lambda)):
            arguments = node.args
            names = [argument.arg for argument in (*arguments.posonlyargs, *arguments.args, *arguments.kwonlyargs)]
            names += [argument.arg for argument in (arguments.vararg, arguments.kwarg) if argument]
            if name.id in names:
                return node if isinstance(node, FUNCTIONS) else None
        node = node.parent
    return None


