# Pylint's test data

The files in this folder are copied unchanged from Pylint 4.1.5 (https://github.com/pylint-dev/pylint/tree/v4.1.5).
Pylint is licensed under the GPL, version 2 or later. The licence text is in `LICENSE` at the top of this
repo, and `PYLINT_CONTRIBUTORS.txt` lists Pylint's authors.

- `functional/` holds the Python files from Pylint's `tests/functional/`.
- `messages/` holds the `good.py` and `bad.py` examples from Pylint's `doc/data/messages/`, for each check in `tests/checks.txt`.

`tests/expected/` records what Pylint reports for each of these files when it runs with `tests/pylintrc`.
