# Where the linter differs from Pylint

`parity.md` gives the numbers for each check. This page gives the reasons. `bin/compare --list` prints every difference, and `tests/accepted_differences/` records them.

The linter decides everything from the file it is given. It does no type inference across modules, and it never imports or reads another module. Every difference below follows from that, except the two marked as deliberate.

## Left out

- **no-name-in-module.** Every case needs the contents of the imported module (`from os import pizza`). The check is in `messages.py`, but nothing reports it.

## Deliberate differences

- **not-callable on a method the class defines.** Pylint reports `self.__dict__()` as not callable when the class defines a `__dict__` method. The method is callable, so the linter stays silent. All 94 not-callable findings in the real submissions, and both in the exemplars, are this case or a decorator defined in a class body.
- **`# pylint: disable=all`** and `skip-file` give no findings at all, as in Pylint. Pylint also reports `file-ignored`, which is outside the 151 checks.

## Findings Pylint reaches through other modules

The linter misses these (the counts are from Pylint's functional tests and examples):

- **Standard library and third-party classes.** Pylint knows the signature of a dataclass's generated `__init__`, of `functools.partial`, of typing generics and of attrs classes. This affects no-value-for-parameter (13), unsubscriptable-object (9), too-many-function-args (4), not-callable (8), invalid-sequence-index (2), disallowed-name on attrs fields (4), and single findings of try-except-raise, assignment-from-no-return, method-hidden, unreachable and attribute-defined-outside-init.
- **Values from imports.** `os.environ.keys()`, numpy arrays and `math.pi` affect consider-iterating-dictionary (1), use-implicit-booleaness-not-comparison (3) and invalid-name (2).
- **Wildcard imports.** `from X import *` binds nothing in the linter. unused-wildcard-import is reported only when the import is plainly unused (5 missed), and a name that comes from a wildcard import is reported as undefined-variable (2 extra).
- **Sibling files.** import-self and unused-wildcard-import depend on other files in the same folder (4).
- **Values that change after assignment.** A module-level name changed by `+=` keeps its kind in Pylint (10 disallowed-name findings in one test file).

The linter reports these and Pylint doesn't:

- **Methods that override a standard library method.** Pylint skips unused-argument, disallowed-name and no-self-use for a method that overrides one from a base class. The linter sees base classes defined in the file, and knows the enum, NamedTuple and TypedDict bases by name. For any other imported base it treats the method as new. This gives 5 extra unused-argument, 1 extra no-self-use and 2 extra disallowed-name or invalid-name findings in Pylint's tests, and one in the exemplars: `paasio.py` line 45, where `write(self, b)` overrides `io.BufferedRandom.write`.
- **Dataclass internals.** One extra undefined-variable comes from a name that astroid's dataclass support defines.

## Disable comments

The linter follows Pylint's rules for where a `# pylint: disable=...` comment applies (`tests/cases/disable_comments.py` shows them). It accepts message symbols, ids, old names, categories (`C`, `R`, `W`, `E`) and the old `disable-msg` spelling, and reports unknown-option-value for anything else.
