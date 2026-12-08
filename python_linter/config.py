"""The settings from the Python analyzer's .pylintrc that the checks use."""
import re

BAD_NAMES = frozenset({"x", "y", "i", "l", "a", "b", "j", "o", "z"})
BAD_NAME_PATTERNS = (re.compile(r"^.{1,2}$"),)
GOOD_NAMES = frozenset({"main"})
DOCSTRING_MIN_LENGTH = 5

DEFINING_ATTR_METHODS = ("__init__", "__new__", "setUp")
EXCLUDE_PROTECTED = frozenset({"_asdict", "_fields", "_replace", "_source", "_make"})
VALID_CLASSMETHOD_FIRST_ARG = ("cls", "class_")
VALID_METACLASS_CLASSMETHOD_FIRST_ARG = ("mcs",)

MAX_ARGS = 5
MAX_POSITIONAL_ARGUMENTS = 5
MAX_ATTRIBUTES = 7
MAX_BOOL_EXPR = 5
MAX_BRANCHES = 12
MIN_PUBLIC_METHODS = 2
MAX_NESTED_BLOCKS = 5

BAD_FUNCTIONS = frozenset({"map", "filter"})
NEVER_RETURNING_FUNCTIONS = frozenset({"sys.exit", "argparse.parse_error"})

DUMMY_VARIABLES = re.compile(r"^\*{0,2}(_$|unused_|dummy_)")
IGNORED_ARGUMENT_NAMES = re.compile(r"_.*|^ignored_|^unused_")
REDEFINING_BUILTINS_MODULES = frozenset({"six", "six.moves", "past.builtins", "future.builtins", "functools"})
ALLOW_GLOBAL_UNUSED_VARIABLES = True

INDENT_STRING = "    "
SINGLE_LINE_IF_STMT = True
SINGLE_LINE_CLASS_STMT = False
MIXIN_CLASS_PATTERN = re.compile(r".*[Mm]ixin")
