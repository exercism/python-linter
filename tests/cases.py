"""Read the case files in tests/cases/.

A case file starts with `# checks: symbol, symbol`, which names the checks it tests.
A line that should get a finding ends with `# [symbol]`, or `# [symbol, symbol]` for several.
`# [theirs: symbol]` marks a finding that only Pylint gives, and `# [ours: symbol]` one that only we give.
"""
import re
from collections import Counter
from pathlib import Path

CASES = Path(__file__).resolve().parent / "cases"
MARKER = re.compile(r"#\s*\[(?:(theirs|ours):\s*)?([\w\-, ]+)\]\s*$")
CHECKS = re.compile(r"#\s*checks:\s*(.+)")


def paths():
    return sorted(CASES.glob("*.py"))


def read(path):
    """Return (symbols, ours, pylint). The last two are Counters of (line, symbol)."""
    lines = path.read_text().splitlines()
    symbols = {symbol.strip() for symbol in CHECKS.match(lines[0]).group(1).split(",")}
    ours, pylint = Counter(), Counter()
    for number, line in enumerate(lines, start=1):
        match = MARKER.search(line)
        if not match:
            continue
        for symbol in match.group(2).split(","):
            if match.group(1) != "theirs":
                ours[(number, symbol.strip())] += 1
            if match.group(1) != "ours":
                pylint[(number, symbol.strip())] += 1
    return symbols, ours, pylint
