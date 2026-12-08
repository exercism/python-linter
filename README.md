# Exercism Python linter

This linter gives the same findings as the Pylint checks in Exercism's Python analyzer, and is fast enough to run inside the Python test runner's pytest process.

It covers the 151 Pylint checks that fired on Python submissions in the month before it was written (`tests/checks.txt` lists them). Each finding carries Pylint's message id, symbol and text, so the analyzer's existing comments still apply.

It uses only the standard library, and parses each file once with `ast`.

## Installing

```
pip install exercism-python-linter
```

It needs Python 3.11 or newer. The import package is `python_linter`.

## Using it

```python
from python_linter import lint

for finding in lint(source, "two_fer.py"):
    print(finding.line, finding.column, finding.id, finding.symbol, finding.message)
```

`lint` returns a sorted list of `Finding(line, column, id, symbol, message, end_line, end_column)`. The line, column, end line and end column are the ones Pylint reports. `end_line` and `end_column` are `None` for a finding about a whole line or file. If the file doesn't parse, it returns one `syntax-error` finding. If a check raises an exception, `lint` skips that check. Pass `strict=True` to raise the exception.

`bin/lint <file> ...` prints the findings for files.

The linter honours `# pylint: disable=...`, `disable-next`, `enable` and `skip-file` comments in the way Pylint does.

## Differences from Pylint

The linter does no type inference across modules, and never imports or reads another module. Where Pylint infers a value, the linter decides only what the file itself shows: a literal, a name with a plain assignment, a function or class defined in the file, a method of the same class, or a builtin called by name.

`docs/parity.md` shows, for each check, how many findings Pylint and the linter give on four sets of files. `docs/differences.md` explains every difference.

## Speed

`bin/benchmark` times the linter per file, and `bin/benchmark --checks` shows the slowest checks. On a laptop, a file takes a median of about 1.3 ms on the track's example solutions and about 1.6 ms on the golden submissions (p95 about 5 ms), with every check running. Importing the linter takes about 30 ms, once per process.

## How it is organised

- `python_linter/linter.py` runs the checks over one file. `module.py` holds the parsed file and a cache for facts that several checks share, `registry.py` the list of checks, and `suppressions.py` the disable comments.
- `python_linter/checks/` holds the checks, one module per topic. A check is a generator registered with `@on(<ast node types>)`. It takes `(node, module)` and yields `(symbol, where, arguments)`. The variables checks are one walk over the file, split across `checks/variables/`.
- `python_linter/messages.py` holds each message's id and text, and `config.py` the analyzer's Pylint settings.

The checks share these modules to work out what the code means:

- `astutils.py` holds small helpers for reading the syntax tree.
- `scopes.py` and `bindings.py` model the names each scope binds, in the order astroid records them. `lookup.py` finds the bindings a name can refer to where it is used, as astroid's lookup does.
- `names.py` answers what a name refers to: a builtin, a definition in the file, an import or an assigned value.
- `classes/` models the file's classes: their bases (`bases.py`), the methods and names they define (`members.py`), the attributes their instances get (`attributes.py`), and their ancestors as Pylint's inference finds them (`inferred.py`).
- `values/` works out what an expression evaluates to. `inference.py` and `calls.py` follow Pylint's `safe_infer`, `kinds.py` gives a value's type name, and `instances.py` gives the class of a value.
- `naming_styles.py`, `graph.py` and `dunder_methods.py` hold Pylint's naming styles, its comparison graph and its list of special methods.

Much of the code is adapted from Pylint, and the scope model from astroid. Each such file names the file it came from. See `NOTICE`.

## Staying in sync with Pylint

`tests/pylint/` holds Pylint 4.1.5's functional test files and documentation examples. `tests/exemplars/` holds the Python track's example solutions. `tests/golden/` holds about 2,400 real student submissions, up to 25 for each check, so this repo must stay private. `tests/expected/` records what Pylint reports for every one of those files when it runs with the analyzer's config (`tests/pylintrc`).

- `bin/compare` shows, check by check, how many findings Pylint gives, how many we give, how many match on line and symbol, and how many of those differ in column or end position ("moved"). `bin/compare --list` prints each difference.
- `tests/accepted_differences/` records the known differences. `tests/test_parity.py` fails if the differences change in either direction. After checking a change with `bin/compare --list`, record it with `bin/compare --accept`.
- `tests/cases/` holds our own small case files. A line that should get a finding ends with `# [symbol]`. `bin/check-cases` checks the markers against the real Pylint, and `tests/test_cases.py` checks them against this linter.

To set up Pylint for these tools:

```
uv venv --python 3.13 .venv
uv pip install --python .venv/bin/python pylint==4.1.5 pytest
.venv/bin/python -m pytest
```

To move to a new Pylint version, install it, copy its test data into `tests/pylint/`, and run `bin/record-pylint <folder> <expected.json>` for each folder, `bin/record-pylint-names` and `bin/record-pylint-messages`.

## Releasing

To release a new version, change `version` in `pyproject.toml` and commit it. Then tag the commit `vX.Y.Z` (for example `v1.0.1`) and push the tag. The `publish.yml` workflow tests the linter, builds it and publishes it to PyPI.

## Licence

This project is licensed under the GPL, version 2 or later, the same licence as Pylint, because it contains code and test data from Pylint. See `LICENSE`, `NOTICE` and `PYLINT_CONTRIBUTORS.txt`.
