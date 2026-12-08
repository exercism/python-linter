"""`# pylint: disable=...` comments, and which findings they switch off."""
import ast
import re
import tokenize


PRAGMA = re.compile(r"#.*?\bpylint:\s*([^#\n]*)")
ACTION = re.compile(r"\b(disable-next|disable|enable)\s*=\s*([\w\-]+(?:\s*,\s*[\w\-]+)*)")
SKIP_FILE = re.compile(r"\bskip-file\b|\bdisable-all\b")
CATEGORIES = frozenset("IRCWEF")
BLOCK_FIELDS = ("body", "orelse", "finalbody")
END_OF_FILE = 10**9


class Suppressions:
    def __init__(self, module):
        self.skip_file = False
        self.unknown_options = []
        self._ranges = []
        if "pylint:" in module.source:
            self._read(module)

    def suppresses(self, finding):
        enabled = True
        for first, last, names, enables in self._ranges:
            if first <= finding.line <= last and names & {finding.symbol, finding.id, finding.id[0], "all"}:
                enabled = enables
        return not enabled

    def _read(self, module):
        for token in module.tokens:
            if token.type != tokenize.COMMENT:
                continue
            match = PRAGMA.search(token.string)
            if not match:
                continue
            line, text = token.start[0], match.group(1)
            if SKIP_FILE.search(text):
                self.skip_file = True
                return
            for action, value in ACTION.findall(text):
                names = frozenset(name.strip() for name in value.split(","))
                if action == "disable" and "all" in names:
                    self.skip_file = True
                    return
                self._report_unknown(names, action, line)
                if action == "disable-next":
                    self._ranges.append((line + 1, line + 1, names, False))
                else:
                    first, last = covered_lines(module.tree, line)
                    self._ranges.append((first, last, names, action == "enable"))

    def _report_unknown(self, names, action, line):
        from .pylint_names import NAMES
        for name in sorted(names):
            if name not in NAMES and name not in CATEGORIES and name != "all":
                self.unknown_options.append((line, action, name))


def covered_lines(tree, line):
    """The first and last line that a comment on `line` applies to.

    Pylint gives the comment to the smallest node that has the line inside it.
    A comment inside a statement applies up to the end of that statement.
    A comment on its own line in a block applies up to the end of that block.
    """
    node = innermost(tree, line)
    if isinstance(node, ast.Module):
        return line, END_OF_FILE
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        return _lines_in_definition(node, line)
    for field in BLOCK_FIELDS:
        block = getattr(node, field, None)
        if isinstance(block, list) and block and isinstance(block[0], ast.stmt):
            if _starts_block(node, field, block, line):
                if field == "finalbody" and line < block[0].lineno:
                    return line, block[0].end_lineno
                return line, block[-1].end_lineno
    return line, node.end_lineno


def innermost(node, line):
    for child in ast.iter_child_nodes(node):
        if _is_docstring(node, child):
            continue
        if getattr(child, "lineno", None) is not None and child.lineno <= line <= child.end_lineno:
            return innermost(child, line)
    return node


def _lines_in_definition(node, line):
    statements = [child for child in node.body if not _is_docstring(node, child)]
    first = statements[0].lineno if statements else node.end_lineno
    signature_end = node.body[0].lineno - 1
    if isinstance(node, ast.ClassDef):
        return (node.lineno if line <= first else line), node.end_lineno
    if line <= signature_end:
        return line, line
    return (node.lineno if line <= first else line), node.end_lineno


def _starts_block(node, field, block, line):
    """True if `line` is in this block, or on the line that opens it."""
    if block[0].lineno <= line <= block[-1].end_lineno:
        return True
    if field == "body":
        return isinstance(node, (ast.Try, ast.TryStar)) and line == node.lineno
    return _end_of_earlier_blocks(node, field) < line < block[0].lineno


def _end_of_earlier_blocks(node, field):
    handlers = getattr(node, "handlers", None)
    earlier = handlers[-1].body if handlers else node.body
    if field == "finalbody" and node.orelse:
        earlier = node.orelse
    return earlier[-1].end_lineno


def _is_docstring(parent, child):
    return (isinstance(parent, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
            and parent.body and parent.body[0] is child
            and isinstance(child, ast.Expr) and isinstance(child.value, ast.Constant)
            and isinstance(child.value.value, str))
