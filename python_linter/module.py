"""One Python file, parsed once and shared by every check."""
import ast
import io
import tokenize
import warnings
from collections import defaultdict
from functools import cached_property
from pathlib import Path

# The parser reuses one instance of each of these for the whole tree, so they can't have a parent.
SHARED_NODES = (ast.expr_context, ast.operator, ast.cmpop, ast.boolop, ast.unaryop)


class Module:
    def __init__(self, source, filename):
        self.source = source
        self.filename = filename
        self.name = Path(filename).stem
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            self.tree = ast.parse(source, filename)
        self.nodes = self._index()

    def of_type(self, *node_types):
        """Every node of the given types, in no particular order."""
        for node_type in node_types:
            yield from self.nodes.get(node_type, ())

    @cached_property
    def lines(self):
        return self.source.splitlines()

    @cached_property
    def tokens(self):
        try:
            return list(tokenize.generate_tokens(io.StringIO(self.source).readline))
        except (tokenize.TokenError, SyntaxError):
            return []

    @cached_property
    def suppressions(self):
        from .suppressions import Suppressions
        return Suppressions(self)

    @cached_property
    def bound_names(self):
        """Every name that the file assigns, defines, imports or takes as a parameter, in any scope."""
        names = {node.id for node in self.of_type(ast.Name) if not isinstance(node.ctx, ast.Load)}
        names.update(node.arg for node in self.of_type(ast.arg))
        names.update(node.name for node in self.of_type(ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
        names.update(node.name for node in self.of_type(ast.ExceptHandler) if node.name)
        for node in self.of_type(ast.Import, ast.ImportFrom):
            names.update((alias.asname or alias.name).split(".")[0] for alias in node.names)
        for node in self.of_type(ast.MatchAs, ast.MatchStar):
            names.add(node.name)
        for node in self.of_type(ast.MatchMapping):
            names.add(node.rest)
        return names

    @cached_property
    def scopes(self):
        from .scopes import Scopes
        return Scopes(self)

    def _index(self):
        """Give every node a `parent` and group the nodes by type."""
        nodes = defaultdict(list)
        self.tree.parent = None
        stack = [self.tree]
        while stack:
            node = stack.pop()
            nodes[type(node)].append(node)
            for field in node._fields:
                value = getattr(node, field, None)
                if type(value) is list:
                    for item in value:
                        if isinstance(item, ast.AST):
                            item.parent = node
                            stack.append(item)
                elif isinstance(value, ast.AST) and not isinstance(value, SHARED_NODES):
                    value.parent = node
                    stack.append(value)
        return nodes
