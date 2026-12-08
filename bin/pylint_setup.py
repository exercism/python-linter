"""A Pylint linter loaded with the plugins named in tests/pylintrc, for the record-* scripts."""
import re
from pathlib import Path

from pylint import lint

ROOT = Path(__file__).resolve().parent.parent


def linter():
    rc = (ROOT / "tests" / "pylintrc").read_text()
    plugins = [match for line in rc.splitlines() if "#" not in line
               for match in re.findall(r"pylint\.extensions\.\w+", line)]
    pylinter = lint.PyLinter()
    pylinter.load_default_plugins()
    pylinter.load_plugin_modules(plugins)
    return pylinter
