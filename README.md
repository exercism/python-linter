# Exercism Python linter

This linter gives the same findings as the Pylint checks in Exercism's Python analyzer, and is fast enough to run inside the Python test runner's pytest process.

It covers the 151 Pylint checks that fired on Python submissions in the month before it was written (`tests/checks.txt` lists them). Each finding carries Pylint's message id, symbol and text, so the analyzer's existing comments still apply.

It uses only the standard library, and parses each file once with `ast`.

## Using it

```python
from python_linter import lint

for finding in lint(source, "two_fer.py"):
    print(finding.line, finding.column, finding.id, finding.symbol, finding.message)
```

`lint` returns a sorted list of `Finding(line, column, id, symbol, message)`. If the file doesn't parse, it returns one `syntax-error` finding. If a check raises an exception, `lint` skips that check. Pass `strict=True` to raise the exception.

`bin/lint <file> ...` prints the findings for files.

The linter honours `# pylint: disable=...`, `disable-next`, `enable` and `skip-file` comments in the way Pylint does.

## Differences from Pylint

The linter does no type inference and never reads another module. Where Pylint infers a value, the linter decides only what the file itself shows: a literal, a name with one plain assignment, a function or class defined in the file, a method of the same class, or a builtin called by name. `docs/differences.md` lists what this changes for each check.

## How it is organised

- `python_linter/linter.py` runs the checks over one file. `module.py` holds the parsed file, `registry.py` the list of checks, `suppressions.py` the disable comments.
- `python_linter/checks/` holds the checks, one module per topic. A check is a generator registered with `@on(<ast node types>)`. It takes `(node, module)` and yields `(symbol, where, arguments)`.
- `python_linter/messages.py` holds each message's id and text, and `config.py` the analyzer's Pylint settings.
- `python_linter/scopes.py` models which names each scope binds, for the variables checks.

Much of the check logic is adapted from Pylint. Each such file names the Pylint file it came from. See `NOTICE`.

## Staying in sync with Pylint

`tests/pylint/` holds Pylint 4.1.5's functional test files and documentation examples. `tests/exemplars/` holds the Python track's example solutions. `tests/expected/` records what Pylint reports for every one of those files when it runs with the analyzer's config (`tests/pylintrc`).

- `bin/compare` shows, check by check, how many findings Pylint gives, how many we give, and how many match. `bin/compare --list` prints each difference.
- `tests/accepted_differences/` records the known differences. `tests/test_parity.py` fails if the differences change in either direction. After checking a change with `bin/compare --list`, record it with `bin/compare --accept`.
- `tests/cases/` holds our own small case files. A line that should get a finding ends with `# [symbol]`. `bin/check-cases` checks the markers against the real Pylint, and `tests/test_cases.py` checks them against this linter.

To set up Pylint for these tools:

```
uv venv --python 3.13 .venv
uv pip install --python .venv/bin/python pylint==4.1.5 pytest
.venv/bin/python -m pytest
```

To move to a new Pylint version, install it, copy its test data into `tests/pylint/`, and run `bin/record-pylint <folder> <expected.json>` for each folder, `bin/record-pylint-names` and `bin/record-pylint-messages`.

`bin/benchmark` times the linter per file, and `bin/benchmark --checks` shows the slowest checks.

## Licence

This project is licensed under the GPL, version 2 or later, the same licence as Pylint, because it contains code and test data from Pylint. See `LICENSE`, `NOTICE` and `PYLINT_CONTRIBUTORS.txt`.
