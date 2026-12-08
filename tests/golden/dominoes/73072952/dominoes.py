"""Order a set of dominoes into a closed chain."""


def _extend(chain, remaining):
    if not remaining:
        return chain if chain[0][0] == chain[-1][1] else None

    for index, stone in enumerate(remaining):
        others = remaining[:index] + remaining[index + 1:]
        for oriented in {stone, stone[::-1]}:
            if oriented[0] == chain[-1][1]:
                result = _extend(chain + [oriented], others)
                if result:
                    return result
    return None


def can_chain(dominoes):
    """Return a closed chain using every domino, or None if impossible."""
    if not dominoes:
        return []
    return _extend([dominoes[0]], list(dominoes[1:]))