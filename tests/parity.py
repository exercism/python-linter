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
    """Return {path: (pylint, ours)} where each side is a Counter of (line, symbol).

    Files that Pylint couldn't parse are left out, and so are editor lock files (.#name.py), which Pylint ignores.
    """
    expected = json.loads(Path(expected_path).read_text())
    results = {}
    for path, recorded in expected.items():
        symbols = {symbol for _, symbol in recorded}
        if "syntax-error" in symbols or "pylint-failed" in symbols or Path(path).name.startswith(".#"):
            continue
        pylint = Counter((line, symbol) for line, symbol in recorded if symbol in MESSAGES)
        source = (Path(folder) / path).read_bytes().decode("utf-8", errors="replace")
        ours = Counter((finding.line, finding.symbol) for finding in lint(source, path, strict=True))
        results[path] = (pylint, ours)
    return results


def differences(results):
    """Return {path: [[line, symbol, "missing" or "extra"], ...]} for the files that differ."""
    found = {}
    for path, (pylint, ours) in results.items():
        rows = [[line, symbol, "missing"] for line, symbol in (pylint - ours).elements()]
        rows += [[line, symbol, "extra"] for line, symbol in (ours - pylint).elements()]
        if rows:
            found[path] = sorted(rows)
    return found


def totals(results):
    """Return {symbol: [pylint, ours, both]} counted over every file."""
    counts = {}
    for pylint, ours in results.values():
        for index, side in enumerate((pylint, ours, pylint & ours)):
            for (_, symbol), count in side.items():
                counts.setdefault(symbol, [0, 0, 0])[index] += count
    return counts


def accepted_path(corpus):
    return TESTS / "accepted_differences" / f"{corpus}.json"


def load_accepted(corpus):
    path = accepted_path(corpus)
    return json.loads(path.read_text()) if path.exists() else {}


def save_accepted(corpus, found):
    lines = [f"{json.dumps(path)}: {json.dumps(rows)}" for path, rows in sorted(found.items())]
    accepted_path(corpus).write_text("{\n" + ",\n".join(lines) + "\n}\n")
