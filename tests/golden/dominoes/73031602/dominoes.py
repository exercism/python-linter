from collections import Counter


def can_chain(dominoes):
    if not dominoes:
        return []

    # Quick rejection: in a closed chain every number must appear an even
    # number of times (each one is matched on both sides of a join).
    counts = Counter(n for domino in dominoes for n in domino)
    if any(c % 2 for c in counts.values()):
        return None

    def extend(chain, remaining):
        if not remaining:
            return chain if chain[0][0] == chain[-1][1] else None

        end = chain[-1][1]
        tried = set()
        for i, (a, b) in enumerate(remaining):
            if (a, b) in tried:      # skip identical dominoes at this step
                continue
            tried.add((a, b))
            rest = remaining[:i] + remaining[i + 1:]
            for domino in {(a, b), (b, a)}:
                if domino[0] == end:
                    result = extend(chain + [domino], rest)
                    if result:
                        return result
        return None

    # In a cycle, any domino can be the starting point, so fix the first one
    # and only try both of its orientations.
    first = dominoes[0]
    for start in {first, first[::-1]}:
        result = extend([start], list(dominoes[1:]))
        if result:
            return result
    return None