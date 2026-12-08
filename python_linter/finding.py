from typing import NamedTuple


class Finding(NamedTuple):
    line: int
    column: int
    id: str
    symbol: str
    message: str
