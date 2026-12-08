from collections import Counter

import pytest

from python_linter import lint

from . import cases


@pytest.mark.parametrize("path", cases.paths(), ids=lambda path: path.stem)
def test_case(path):
    symbols, expected, _ = cases.read(path)
    findings = lint(path.read_text(), path.name, strict=True)
    found = Counter((finding.line, finding.symbol) for finding in findings if finding.symbol in symbols)
    assert found == expected
