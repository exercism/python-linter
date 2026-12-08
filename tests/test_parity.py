"""The differences from Pylint must be exactly the ones recorded in tests/accepted_differences/.

After a change that removes or adds differences, check them with `bin/compare --list`,
then record them with `bin/compare --accept`.
"""
import pytest

from . import parity


@pytest.mark.parametrize("corpus", parity.CORPORA)
def test_differences_are_the_accepted_ones(corpus):
    folder, expected = parity.CORPORA[corpus]
    found = parity.differences(parity.compare(folder, expected))
    assert found == parity.load_accepted(corpus)
