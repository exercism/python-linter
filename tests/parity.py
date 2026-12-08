"""Compare this linter's findings with the findings recorded from Pylint."""
import json
from collections import Counter
from pathlib import Path

from python_linter import lint
from python_linter.messages import MESSAGES

TESTS = Path(__file__).resolve().parent
CORPORA = {
    "functional": (TESTS / "pylint" / "functional", TESTS / "expected" / "functional.json"),
    "messages": (TESTS / "pylint" / "messages", TESTS / "expected" / "messages.json"),
    "exemplars": (TESTS / "exemplars", TESTS / "expected" / "exemplars.json"),
    "golden": (TESTS / "golden", TESTS / "expected" / "golden.json"),
}


def compare(folder, expected_path):
    """Return {path: (pylint, ours)} where each side is a Counter of (line, symbol, column, end line, end column).

    An end line or end column of 0 means there is none.
    Files that Pylint couldn't parse are left out, and so are editor lock files (.#name.py), which Pylint ignores.
    """
    expected = json.loads(Path(expected_path).read_text())
    results = {}
    for path, recorded in expected.items():
        symbols = {row[1] for row in recorded}
        if "syntax-error" in symbols or "pylint-failed" in symbols or Path(path).name.startswith(".#"):
            continue
        pylint = Counter(tuple(row) for row in recorded if row[1] in MESSAGES)
        source = (Path(folder) / path).read_bytes().decode("utf-8", errors="replace")
        ours = Counter(
            (finding.line, finding.symbol, finding.column, finding.end_line or 0, finding.end_column or 0)
            for finding in lint(source, path, strict=True)
        )
        results[path] = (pylint, ours)
    return results


def by_line(positions):
    """Count findings by (line, symbol), leaving the columns and end positions out."""
    counts = Counter()
    for (line, symbol, *_), count in positions.items():
        counts[(line, symbol)] += count
    return counts


def differences(results):
    """Return {path: [[line, symbol, kind], ...]} for the files that differ.

    The kind is "missing" (only Pylint reports it), "extra" (only we report it),
    or "position" (both report it, at different columns or with a different end).
    """
    found = {}
    for path, (pylint, ours) in results.items():
        pylint_lines, our_lines = by_line(pylint), by_line(ours)
        rows = [[line, symbol, "missing"] for line, symbol in (pylint_lines - our_lines).elements()]
        rows += [[line, symbol, "extra"] for line, symbol in (our_lines - pylint_lines).elements()]
        moved = (pylint_lines & our_lines) - by_line(pylint & ours)
        rows += [[line, symbol, "position"] for line, symbol in moved.elements()]
        if rows:
            found[path] = sorted(rows)
    return found


def totals(results):
    """Return {symbol: [pylint, ours, both, same position]} counted over every file."""
    counts = {}
    for pylint, ours in results.values():
        pylint_lines, our_lines = by_line(pylint), by_line(ours)
        sides = (pylint_lines, our_lines, pylint_lines & our_lines, by_line(pylint & ours))
        for index, side in enumerate(sides):
            for (_, symbol), count in side.items():
                counts.setdefault(symbol, [0, 0, 0, 0])[index] += count
    return counts


def accepted_path(corpus):
    return TESTS / "accepted_differences" / f"{corpus}.json"


def load_accepted(corpus):
    path = accepted_path(corpus)
    return json.loads(path.read_text()) if path.exists() else {}


def save_accepted(corpus, found):
    lines = [f"{json.dumps(path)}: {json.dumps(rows)}" for path, rows in sorted(found.items())]
    accepted_path(corpus).write_text("{\n" + ",\n".join(lines) + "\n}\n")
