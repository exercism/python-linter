# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# Derived from Pylint's pylint/checkers/utils.py (safe_infer) and astroid's model of builtins. See NOTICE.

"""Work out what a call returns, where the file's own syntax decides it."""
import ast

from ..astutils import FUNCTIONS, class_member, decorator_names, docstring_node, walk_scope
from . import values
from .name_bindings import qualified_name

# Astroid's own model of str gives these methods a str or an int result.
STR_METHODS = frozenset({"join", "replace", "format", "capitalize", "title", "lower", "upper", "swapcase",
                         "index", "find", "count", "strip", "lstrip", "rstrip", "rjust", "center", "ljust"})
STR_INT_METHODS = frozenset({"index", "find", "count"})
CONVERSIONS = (str, int, bool, len)
CLASS_FACTORIES = frozenset({"collections.namedtuple", "typing.NamedTuple"})


def infer_call(node, module, depth, context):
    """What a call returns: an instance of a class, a function's result, or a builtin's or str method's result."""
    function = node.func
    if qualified_name(function, module) in CLASS_FACTORIES:
        return values.Inferred("class", node)
    if isinstance(function, ast.Attribute):
        return _infer_method_call(node, module, depth, context)
    callee = values.infer(function, module, depth, context)
    if not callee:
        return None
    if callee.kind == "class" and isinstance(callee.value, ast.ClassDef):
        return values.Inferred("instance", callee.value)
    if callee.kind == "function" and isinstance(callee.value, FUNCTIONS):
        return _infer_function_result(callee.value, node, module, depth, context)
    if any(callee.value is builtin for builtin in CONVERSIONS):
        return _infer_builtin_conversion(callee.value, node, module, depth, context)
    if callee.kind == "class" and isinstance(callee.value, type) and callee.value is not type:
        return values.Inferred("instance", callee.value)
    return None


def _infer_function_result(function, call, module, depth, context, bound_receiver=False):
    """What a call to a function defined in the file returns, with its parameters bound to the call's arguments.

    A recursive call is left uninferred, so that inference stays fast.
    """
    if isinstance(function, ast.AsyncFunctionDef) or function.decorator_list or id(function) in (context or {}):
        return None
    returns = _return_values(function)
    if returns is None:
        return None
    if not returns:
        return None if _is_placeholder(function) else values.Inferred("const", None)
    arguments = _bind_arguments(function, call, bound_receiver)
    if arguments is None:
        return None
    inner = {**(context or {}), id(function): arguments}
    return values.same_type([values.infer(value, module, depth, inner) if value is not None
                             else values.Inferred("const", None) for value in returns])


def _return_values(function):
    """The value of each `return` in the function (None for a bare `return`), or None for a generator."""
    found = getattr(function, "_return_values", values.MISSING)
    if found is values.MISSING:
        found = []
        for node in walk_scope(function):
            if isinstance(node, (ast.Yield, ast.YieldFrom)):
                found = None
                break
            if isinstance(node, ast.Return):
                found.append(node.value)
        function._return_values = found
    return found


def _is_placeholder(function):
    """True for a body that astroid takes as a stub: empty, `...`, `pass` or `raise` first, or abstract."""
    body = function.body[1:] if docstring_node(function) is not None else function.body
    if not body or "abstractmethod" in decorator_names(function) or "abc.abstractmethod" in decorator_names(function):
        return True
    first = body[0]
    if isinstance(first, (ast.Raise, ast.Pass)):
        return True
    return len(body) == 1 and isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and (
        first.value.value is ...)


def _bind_arguments(function, call, bound_receiver):
    """Map each parameter name to the expression the call passes for it, or to its default."""
    parameters = function.args.posonlyargs + function.args.args
    if bound_receiver:
        parameters = parameters[1:]
    if any(isinstance(argument, ast.Starred) for argument in call.args) or len(call.args) > len(parameters):
        return None
    bound = {parameter.arg: argument for parameter, argument in zip(parameters, call.args)}
    defaults = function.args.defaults
    for parameter, default in zip(parameters[len(parameters) - len(defaults):], defaults):
        bound.setdefault(parameter.arg, default)
    for parameter, default in zip(function.args.kwonlyargs, function.args.kw_defaults):
        if default is not None:
            bound[parameter.arg] = default
    for keyword in call.keywords:
        if keyword.arg is None:
            return None
        bound[keyword.arg] = keyword.value
    return bound


def _infer_builtin_conversion(function, node, module, depth, context):
    if node.keywords or len(node.args) > 1:
        return None
    if not node.args:
        return values.Inferred("const", function()) if function is not len else None
    argument = values.infer(node.args[0], module, depth, context)
    if function is str:
        text = values.apply_safely(str, argument.value) if argument and argument.kind == "const" else None
        return text or values.Inferred("const", "")
    if argument is None:
        return None
    if function is len:
        if argument.kind == "const" and isinstance(argument.value, (str, bytes)):
            return values.Inferred("const", len(argument.value))
        length = values.literal_length(argument)
        return values.Inferred("const", length) if length is not None else None
    if function is int:
        if argument.kind == "const" and isinstance(argument.value, (int, str)):
            return values.apply_safely(int, argument.value) or values.Inferred("const", 0)
        return values.Inferred("const", 0)
    truth = _truth(argument)
    return values.Inferred("const", truth) if truth is not None else None


def _truth(inferred):
    if inferred.kind == "const":
        return bool(inferred.value)
    if values.literal_length(inferred) is not None:
        return bool(values.literal_length(inferred))
    if inferred.kind in ("class", "function", "lambda", "module"):
        return True
    return None


def _infer_method_call(node, module, depth, context):
    receiver = values.infer(node.func.value, module, depth, context)
    if not receiver:
        return None
    method = node.func.attr
    if receiver.kind == "instance" and isinstance(receiver.value, ast.ClassDef):
        definition = class_member(receiver.value, method, module)
        if definition is None or definition.decorator_list:
            return None
        return _infer_function_result(definition, node, module, depth, context, bound_receiver=True)
    if receiver.kind != "const" or not isinstance(receiver.value, str) or method not in STR_METHODS:
        return None
    if method == "format":
        return _infer_format(receiver.value, node, module, depth, context)
    return values.Inferred("const", 0 if method in STR_INT_METHODS else "")


def _infer_format(template, call, module, depth, context):
    """The result of `"template".format(...)` when every argument is a known constant."""
    if values.FORMAT_WIDTH.search(template):
        return None
    positional = [values.infer(argument, module, depth, context) for argument in call.args]
    keywords = {keyword.arg: values.infer(keyword.value, module, depth, context) for keyword in call.keywords}
    if None in keywords or any(item is None or item.kind != "const" for item in (*positional, *keywords.values())):
        return None
    arguments = {name: value.value for name, value in keywords.items()}
    return values.apply_safely(lambda *items: template.format(*items, **arguments),
                               *(item.value for item in positional))
