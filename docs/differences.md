# Where the linter differs from Pylint

`parity.md` gives the numbers for each check. This page gives the reasons. `bin/compare --list` prints every difference, and `tests/accepted_differences/` records them.

The linter decides everything from the file it is given. It does no type inference across modules, and it never imports or reads another module. Every difference below follows from that, except the ones marked as deliberate.

## Left out

- **no-name-in-module.** We decided to skip this check, because every case needs the contents of the imported module (`from os import pizza`). The check is in `messages.py`, but nothing reports it. On the golden submissions Pylint reports it 31 times. 28 of those are `from calendar import FRIDAY, ...`, which is valid code.

## Deliberate differences

- **not-callable on a method the class defines.** Pylint reports `self.__dict__()` as not callable when the class defines a `__dict__` method. The method is callable, so the linter stays silent. All 100 not-callable findings on the golden submissions, and both in the exemplars, are this case (98) or a decorator defined in a class body (2).
- **undefined-variable in a file with a wildcard import.** `from X import *` binds nothing in the linter, so it can't tell which names the import defines. If a file has a wildcard import, the linter reports no undefined-variable in it.
- **`# pylint: disable=all`** and `skip-file` give no findings at all, as in Pylint. Pylint also reports `file-ignored`, which is outside the 151 checks.

## Differences on the golden submissions

Of Pylint's 17,815 findings on the 2,458 golden files, the linter gives 17,665, plus 10 that Pylint doesn't give.

The linter misses:

- not-callable (100) and no-name-in-module (31), as described above.
- Findings that depend on what a wildcard import brings in: unused-wildcard-import (6), redefined-builtin (5, for example `pow` from `from math import *`) and used-before-assignment (3).
- using-constant-test on an imported class (2): after `from datetime import datetime`, Pylint knows that `if datetime:` tests a class.
- disallowed-name on `Q = deque()` (2): Pylint checks the name only because it knows `deque` is a class.
- unnecessary-negation (1) that rests on astroid's model of `str.count`.

The linter reports these and Pylint doesn't:

- disallowed-name (6) and missing-function-docstring (4) in the `paasio` exercise, on `read` and `write` methods that override `io.BufferedRandom`'s. Pylint skips a method that overrides one from a base class. The linter sees base classes defined in the file, and knows the enum, NamedTuple and TypedDict bases by name. For any other imported base it treats the method as new.

## Differences on Pylint's own tests and examples

The linter misses these (the counts are from Pylint's functional tests and examples):

- **Standard library and third-party classes.** Pylint knows the signature of a dataclass's generated `__init__`, of `functools.partial`, of typing generics and of attrs classes. This affects no-value-for-parameter (13), unsubscriptable-object (9), too-many-function-args (4), not-callable (8), invalid-sequence-index (2), disallowed-name on attrs fields (4), and single findings of try-except-raise, assignment-from-no-return, method-hidden, unreachable and attribute-defined-outside-init.
- **Values from imports.** `os.environ.keys()`, numpy arrays and `math.pi` affect consider-iterating-dictionary (1), use-implicit-booleaness-not-comparison (3) and invalid-name (2).
- **Wildcard imports and sibling files.** unused-wildcard-import (5), import-self (1) and no-name-in-module (13).
- **Values that change after assignment.** A module-level name changed by `+=` keeps its kind in Pylint (10 disallowed-name findings in one test file).

The linter reports these and Pylint doesn't: 5 unused-argument, 1 no-self-use and 5 disallowed-name or invalid-name findings, most of them on methods that override a standard library method (one is in the `paasio` exemplar), and 1 undefined-variable on a name that astroid's dataclass support defines.

## Columns and end positions

Every finding that the linter and Pylint both give has the same column, end line and end column, except one: `invalid_name_enum.py` line 39 in Pylint's tests, a field of a class that is both a dataclass and an enum, where astroid's rebuilt node has no end.

## Disable comments

The linter follows Pylint's rules for where a `# pylint: disable=...` comment applies (`tests/cases/disable_comments.py` shows them). It accepts message symbols, ids, old names, categories (`C`, `R`, `W`, `E`) and the old `disable-msg` spelling, and reports unknown-option-value for anything else. As in Pylint, words written after the names count as names: `# pylint: disable=invalid-name short loop variable` gets an unknown-option-value for each of the three words.
