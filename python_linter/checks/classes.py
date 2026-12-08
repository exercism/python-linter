# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# Derived from Pylint's pylint/checkers/utils.py. See NOTICE.

"""Read a class's ancestors and attributes from the file's own syntax."""
import ast
import importlib
import types

from ..astutils import FUNCTIONS, decorator_names
from .name_bindings import qualified_name
from .values import infer

ENUM_CLASSES = frozenset({"enum.Enum", "enum.IntEnum", "enum.StrEnum", "enum.Flag", "enum.IntFlag"})
DATACLASS_PSEUDO_FIELDS = frozenset({"ClassVar", "KW_ONLY", "InitVar"})
ROUTINES = (types.FunctionType, types.BuiltinFunctionType, types.MethodDescriptorType,
            types.WrapperDescriptorType, types.ClassMethodDescriptorType, staticmethod, classmethod, property)
# Astroid reads these modules' classes when a solution subclasses one. Importing them has no side effects.
IMPORTABLE_MODULES = frozenset({
    "abc", "argparse", "array", "ast", "collections", "collections.abc", "contextlib", "dataclasses", "datetime",
    "decimal", "enum", "fractions", "functools", "html.parser", "http.server", "io", "json", "logging", "numbers",
    "queue", "random", "socketserver", "string", "threading", "typing", "unittest", "unittest.mock"})


def bases(class_node, module):
    """Each base class as a ClassDef, a builtin or standard library type, or None when that isn't known."""
    found = []
    for base in class_node.bases:
        if isinstance(base, ast.Subscript):
            base = base.value
        inferred = infer(base, module)
        if inferred and inferred.kind == "class" and isinstance(inferred.value, (ast.ClassDef, type)):
            found.append(inferred.value)
        else:
            found.append(standard_library_class(qualified_name(base, module)))
    return found


def standard_library_class(name):
    """The class a dotted name such as 'unittest.TestCase' names, for modules that are safe to import."""
    if not name or "." not in name:
        return None
    module_name, _, attribute = name.rpartition(".")
    if module_name not in IMPORTABLE_MODULES:
        return None
    found = getattr(importlib.import_module(module_name), attribute, None)
    return found if isinstance(found, type) else None


def ancestors(class_node, module, seen=None):
    """Every known ancestor (ClassDef or builtin type), and whether all of them are known."""
    seen = seen if seen is not None else {id(class_node)}
    found, known = [], True
    for base in bases(class_node, module):
        if base is None or id(base) in seen:
            known = False
            continue
        seen.add(id(base))
        if isinstance(base, type):
            found.extend(base.__mro__)
            continue
        found.append(base)
        more, more_known = ancestors(base, module, seen)
        found.extend(more)
        known = known and more_known
    return [ancestor for ancestor in found if ancestor is not object], known


def overrides_method(class_node, name, module):
    """True if a known ancestor defines a method with this name."""
    for ancestor in ancestors(class_node, module)[0]:
        if isinstance(ancestor, type):
            if isinstance(vars(ancestor).get(name), ROUTINES):
                return True
        elif isinstance(local_definition(ancestor, name), FUNCTIONS):
            return True
    return False


def local_definition(class_node, name):
    """The first statement in the class body that binds the name, or None."""
    for statement in class_node.body:
        if isinstance(statement, (*FUNCTIONS, ast.ClassDef)) and statement.name == name:
            return statement
        targets = _assigned_names(statement)
        if name in targets:
            return statement
    return None


def defined_in_ancestors(class_node, name, module):
    """True if a known ancestor class binds the name in its body."""
    for ancestor in ancestors(class_node, module)[0]:
        if isinstance(ancestor, type):
            if name in vars(ancestor):
                return True
        elif local_definition(ancestor, name) is not None:
            return True
    return False


def is_enum(class_node, module):
    for base in class_node.bases:
        if qualified_name(base, module) in ENUM_CLASSES:
            return True
    return any(isinstance(ancestor, ast.ClassDef) and is_enum(ancestor, module)
               for ancestor in ancestors(class_node, module)[0])


def instance_attributes(class_node, module):
    """Map each attribute assigned on `self` in the class's methods to its first assignment.

    Astroid also makes each field of a dataclass an instance attribute, found at the field's line.
    """
    found = getattr(class_node, "_instance_attributes", None)
    if found is None:
        found = class_node._instance_attributes = _find_instance_attributes(class_node, module)
    return found


def _find_instance_attributes(class_node, module):
    found = {}
    for method in class_node.body:
        if not isinstance(method, FUNCTIONS) or not _takes_instance(method):
            continue
        receiver = method.args.posonlyargs + method.args.args
        if not receiver:
            continue
        name = receiver[0].arg
        for node in ast.walk(method):
            if (isinstance(node, ast.Attribute) and isinstance(node.ctx, ast.Store)
                    and isinstance(node.value, ast.Name) and node.value.id == name):
                previous = found.get(node.attr)
                if previous is None or (node.lineno, node.col_offset) < (previous.lineno, previous.col_offset):
                    found[node.attr] = node
    allowed = slots(class_node, module)
    if allowed is not None:
        found = {name: node for name, node in found.items() if name in allowed}
    if is_dataclass(class_node):
        for statement in class_node.body:
            if (isinstance(statement, ast.AnnAssign) and isinstance(statement.target, ast.Name)
                    and not _is_pseudo_field(statement.annotation, module)):
                found[statement.target.id] = statement.target
    return found


def slots(class_node, module):
    """The attribute names allowed by `__slots__` in the class and its ancestors, or None if any has no slots."""
    names = set()
    for node in (class_node, *ancestors(class_node, module)[0]):
        if isinstance(node, type):
            return None
        declared = _declared_slots(node)
        if declared is None:
            return None
        names |= declared
    return names if ancestors(class_node, module)[1] else None


def _declared_slots(class_node):
    for statement in class_node.body:
        if isinstance(statement, ast.Assign) and any(
                isinstance(target, ast.Name) and target.id == "__slots__" for target in statement.targets):
            value = statement.value
            elements = value.elts if isinstance(value, (ast.Tuple, ast.List, ast.Set)) else [value]
            if all(isinstance(element, ast.Constant) and isinstance(element.value, str) for element in elements):
                return {element.value for element in elements}
            return None
    return None


def is_dataclass(class_node):
    for decorator in class_node.decorator_list:
        target = decorator.func if isinstance(decorator, ast.Call) else decorator
        if isinstance(target, ast.Name) and target.id == "dataclass" or (
                isinstance(target, ast.Attribute) and target.attr == "dataclass"):
            return True
    return False


def instance_attribute_in_ancestors(class_node, name, module):
    return any(isinstance(ancestor, ast.ClassDef) and name in instance_attributes(ancestor, module)
               for ancestor in ancestors(class_node, module)[0])


def _is_pseudo_field(annotation, module):
    """True for a ClassVar, InitVar or KW_ONLY annotation, which doesn't make a dataclass field."""
    if isinstance(annotation, ast.Subscript):
        annotation = annotation.value
    name = qualified_name(annotation, module) or ""
    if isinstance(annotation, ast.Attribute):
        name = annotation.attr
    elif isinstance(annotation, ast.Name) and not name:
        name = annotation.id
    return name.rpartition(".")[2] in DATACLASS_PSEUDO_FIELDS


def _takes_instance(method):
    names = decorator_names(method)
    return "staticmethod" not in names and "classmethod" not in names


def _assigned_names(statement):
    if isinstance(statement, ast.Assign):
        targets = statement.targets
    elif isinstance(statement, (ast.AnnAssign, ast.AugAssign)):
        targets = [statement.target]
    else:
        return ()
    return {node.id for target in targets for node in ast.walk(target) if isinstance(node, ast.Name)}
